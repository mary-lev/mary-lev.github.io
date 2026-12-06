#!/usr/bin/env python3
"""Monthly site update.

Looks for new publications and datasets (ORCID, OpenAlex, Zenodo) and for
GitHub repositories tagged with the portfolio topic, adds what is missing to
_bibliography/papers.bib and _data/repositories.yml, and writes a Markdown
report with freshness warnings (broken links, past posts in the future tense,
newest publication missing from the homepage).

Standard library only. Usage:
    python3 .github/scripts/site_update.py --report report.md [--dry-run]
"""

import argparse
import concurrent.futures
import datetime
import glob
import json
import os
import re
import socket
import urllib.error
import urllib.parse
import urllib.request

ORCID = "0009-0008-2649-0729"
TOPIC = "portfolio"
BIB = "_bibliography/papers.bib"
REPOS = "_data/repositories.yml"
IGNORE = ".github/site-update-ignore.txt"
UA = "mary-lev.github.io site-update"

DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"'<>{},)\]]+", re.I)
URL_RE = re.compile(r"https?://[^\s\"'<>)\]}|`]+")
FUTURE_RE = re.compile(
    r"\b(upcoming|will be presenting|will present|will be held|will take place|"
    r"expected outcomes|expected contributions|key topics to (cover|address))\b",
    re.I,
)


def get(url, accept="application/json", timeout=30, token=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8")


def norm_doi(d):
    d = d.strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d.rstrip(".")


def norm_title(t):
    return re.sub(r"\W+", "", (t or "").lower())


# --------------------------------------------------------------------------
# What the site already has
# --------------------------------------------------------------------------


def known_dois_and_titles():
    dois, titles = set(), set()
    files = [BIB, "llms.txt"] + glob.glob("_projects/*.md") + glob.glob("_data/*.yml")
    for f in files:
        text = open(f, encoding="utf-8").read()
        dois.update(norm_doi(m) for m in DOI_RE.findall(text))
    bib = open(BIB, encoding="utf-8").read()
    for m in re.finditer(r"^\s*title\s*=\s*\{(.+)\},?\s*$", bib, re.M | re.I):
        titles.add(norm_title(m.group(1)))
    return dois, titles


def ignored():
    if not os.path.exists(IGNORE):
        return set()
    lines = open(IGNORE, encoding="utf-8").read().splitlines()
    return {norm_doi(l.split("#")[0]) for l in lines if l.split("#")[0].strip()}


# --------------------------------------------------------------------------
# Sources. Each work is a set of DOIs that belong together (all versions of a
# Zenodo record, a paper and its preprint), plus a title.
# --------------------------------------------------------------------------


def from_orcid():
    data = json.loads(get(f"https://pub.orcid.org/v3.0/{ORCID}/works"))
    works = []
    for g in data.get("group", []):
        ids = g.get("external-ids", {}).get("external-id", [])
        dois = {norm_doi(e["external-id-value"]) for e in ids if e["external-id-type"] == "doi"}
        title = g["work-summary"][0]["title"]["title"]["value"]
        if dois:
            works.append({"dois": dois, "title": title, "source": "ORCID"})
    return works


def from_openalex():
    data = json.loads(get(f"https://api.openalex.org/works?filter=author.orcid:{ORCID}&per-page=200"))
    return [
        {"dois": {norm_doi(r["doi"])}, "title": r.get("title"), "source": "OpenAlex"}
        for r in data.get("results", [])
        if r.get("doi")
    ]


def from_zenodo():
    """Zenodo API; falls back to DataCite (which registers every Zenodo DOI)."""
    try:
        q = urllib.parse.quote(f'creators.orcid:"{ORCID}"')
        data = json.loads(get(f"https://zenodo.org/api/records?q={q}&size=100"))
        return [
            {
                "dois": {norm_doi(h["doi"]), norm_doi(h.get("conceptdoi") or h["doi"])},
                "title": h["metadata"]["title"],
                "source": "Zenodo",
            }
            for h in data["hits"]["hits"]
        ]
    except Exception:
        q = urllib.parse.urlencode(
            {
                "query": f"creators.nameIdentifiers.nameIdentifier:*{ORCID}*",
                "client-id": "cern.zenodo",
                "page[size]": "200",
            }
        )
        data = json.loads(get(f"https://api.datacite.org/dois?{q}"))
        works = []
        for r in data["data"]:
            a = r["attributes"]
            concept = [x["relatedIdentifier"] for x in a.get("relatedIdentifiers", []) if x.get("relationType") == "IsVersionOf"]
            works.append(
                {
                    "dois": {norm_doi(a["doi"])} | {norm_doi(c) for c in concept},
                    "title": a["titles"][0]["title"],
                    "source": "Zenodo (via DataCite)",
                }
            )
        return works


def merge(works):
    """Merge works that share a DOI, so versions and preprints count once."""
    merged = []
    for w in works:
        hit = [m for m in merged if m["dois"] & w["dois"]]
        if hit:
            m = hit[0]
            for other in hit[1:]:
                m["dois"] |= other["dois"]
                m["sources"] |= other["sources"]
                merged.remove(other)
            m["dois"] |= w["dois"]
            m["sources"].add(w["source"])
        else:
            merged.append({"dois": set(w["dois"]), "title": w["title"], "sources": {w["source"]}})
    return merged


def pick_doi(dois):
    """Prefer a publisher DOI; for Zenodo the concept (all versions) DOI, the lowest number."""
    non_preprint = [d for d in dois if not d.startswith(("10.48550/", "10.13140/", "10.26083/"))]
    pool = non_preprint or list(dois)
    zen = sorted((d for d in pool if d.startswith("10.5281/zenodo.")), key=lambda d: int(re.sub(r"\D", "", d) or 0))
    return zen[0] if zen else sorted(pool)[0]


# --------------------------------------------------------------------------
# BibTeX
# --------------------------------------------------------------------------


def bibtex_for(doi, existing_keys):
    raw = get(f"https://doi.org/{doi}", accept="application/x-bibtex; charset=utf-8").strip()
    m = re.match(r"@(\w+)\{([^,]*),", raw)
    if not m:
        raise ValueError("no BibTeX returned")
    author = re.search(r"author\s*=\s*\{+([^,}]+)", raw)
    year = re.search(r"year\s*=\s*\{?(\d{4})", raw)
    title = re.search(r"title\s*=\s*\{+([^}]+)", raw)
    last = re.sub(r"[^a-z]", "", (author.group(1).split()[-1] if author else "anon").lower()) or "anon"
    word = next((w for w in re.findall(r"[a-z]+", (title.group(1) if title else "").lower()) if len(w) > 3), "work")
    key = f"{last}{year.group(1) if year else ''}{word}"
    base, n = key, 1
    while key in existing_keys:
        n += 1
        key = f"{base}{n}"
    existing_keys.add(key)
    entry = f"@{m.group(1).lower()}{{{key},\n  bibtex_show={{true}}," + raw[m.end():]
    return key, entry


# --------------------------------------------------------------------------
# GitHub repositories with the portfolio topic
# --------------------------------------------------------------------------


def new_repositories(token):
    text = open(REPOS, encoding="utf-8").read()
    listed = set(re.findall(r"^\s+-\s+(\S+/\S+)\s*$", text, re.M))
    owners = sorted({r.split("/")[0] for r in listed})
    q = "+".join([f"topic:{TOPIC}"] + [f"user:{o}" for o in owners])
    data = json.loads(get(f"https://api.github.com/search/repositories?q={q}&per_page=100", token=token))
    return [(r["full_name"], (r.get("description") or "").strip()) for r in data["items"] if r["full_name"] not in listed]


def add_repositories(repos):
    lines = open(REPOS, encoding="utf-8").read().splitlines()
    start = lines.index("github_repos:")
    last_item = max(i for i, l in enumerate(lines) if i > start and re.match(r"^\s+-\s+\S+/\S+", l) and i < lines.index("repo_descriptions:"))
    for name, _ in reversed(repos):
        lines.insert(last_item + 1, f"  - {name}")
    for name, desc in repos:
        if desc:
            lines.append(f"  {name}: {json.dumps(desc, ensure_ascii=False)}")
    open(REPOS, "w", encoding="utf-8").write("\n".join(lines) + "\n")


# --------------------------------------------------------------------------
# Freshness checks
# --------------------------------------------------------------------------


def check_url(url):
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": "Mozilla/5.0 (compatible; link-check)"})
        try:
            with urllib.request.urlopen(req, timeout=20):
                return None
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                if method == "GET":
                    return f"{e.code}"
                continue
            return None  # 403, 429, 5xx: often bot blocking or temporary
        except urllib.error.URLError as e:
            # Only a missing domain counts; timeouts and refusals are often bot blocking.
            if isinstance(e.reason, socket.gaierror):
                return "domain not found"
            return None
        except Exception:
            return None
    return None


def broken_links():
    files = (
        glob.glob("_posts/*.md")
        + glob.glob("_projects/*.md")
        + glob.glob("_pages/*.md")
        + [BIB, "llms.txt", "assets/json/resume.json"]
        + glob.glob("_data/*.yml")
    )
    where = {}
    for f in files:
        for u in URL_RE.findall(open(f, encoding="utf-8").read()):
            u = u.rstrip(".,;:'")
            if "{{" in u or "localhost" in u or "example.com" in u:
                continue
            where.setdefault(u, set()).add(f)
    with concurrent.futures.ThreadPoolExecutor(16) as ex:
        results = dict(zip(where, ex.map(check_url, where)))
    return [(u, r, sorted(where[u])) for u, r in sorted(results.items()) if r]


def stale_posts(today):
    out = []
    for f in sorted(glob.glob("_posts/*.md")):
        date = datetime.date.fromisoformat(os.path.basename(f)[:10])
        if date >= today:
            continue
        text = open(f, encoding="utf-8").read()
        m = FUTURE_RE.search(text)
        if m:
            out.append((f, m.group(0)))
    return out


def homepage_gap():
    bib = open(BIB, encoding="utf-8").read()
    years, selected = [], []
    for block in re.split(r"\n(?=@)", bib):
        t = re.match(r"@(\w+)\{", block)
        y = re.search(r"\byear\s*=\s*\{?(\d{4})", block)
        if not t or not y or t.group(1).lower() not in ("article", "inproceedings", "incollection", "book"):
            continue
        title = re.search(r"title\s*=\s*\{+([^}]+)", block)
        years.append((int(y.group(1)), title.group(1) if title else "?"))
        if re.search(r"selected\s*=\s*\{true\}", block):
            selected.append(int(y.group(1)))
    if not years:
        return None
    newest = max(y for y, _ in years)
    if newest in selected:
        return None
    titles = [t for y, t in years if y == newest]
    return newest, titles, sorted(set(selected), reverse=True)


# --------------------------------------------------------------------------


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", required=True)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    today = datetime.date.today()
    report, errors = [], []

    # New publications and datasets
    known, known_titles = known_dois_and_titles()
    skip = ignored()
    works = []
    for fetch in (from_orcid, from_openalex, from_zenodo):
        try:
            works += fetch()
        except Exception as e:
            errors.append(f"{fetch.__name__[5:]}: {e}")
    new = [
        w
        for w in merge(works)
        if not (w["dois"] & known) and not (w["dois"] & skip) and norm_title(w["title"]) not in known_titles
    ]
    bib = open(BIB, encoding="utf-8").read()
    keys = set(re.findall(r"@\w+\{([^,]+),", bib))
    added, failed = [], []
    for w in new:
        doi = pick_doi(w["dois"])
        try:
            key, entry = bibtex_for(doi, keys)
            bib = bib.rstrip("\n") + "\n\n" + entry.rstrip() + "\n"
            added.append((key, w, doi))
        except Exception as e:
            failed.append((w, doi, e))
    if added and not args.dry_run:
        open(BIB, "w", encoding="utf-8").write(bib)

    # New repositories
    try:
        repos = new_repositories(token)
    except Exception as e:
        repos = []
        errors.append(f"GitHub: {e}")
    if repos and not args.dry_run:
        add_repositories(repos)

    # Report
    if added or failed:
        report.append("## New publications and datasets\n")
        report.append(f"Added to `{BIB}`. For each entry:\n")
        for key, w, doi in added:
            report.append(f"- [ ] `{key}`: {w['title']} (https://doi.org/{doi}; {', '.join(sorted(w['sources']))})")
            report.append("  - check the BibTeX; add a `preview` image? mark `selected={true}`?")
        for w, doi, e in failed:
            report.append(f"- [ ] Not added, no BibTeX for https://doi.org/{doi} ({e}): {w['title']}")
        report.append(f"\nTo stop suggesting an item, add its DOI to `{IGNORE}` and close this pull request.\n")
    if repos:
        report.append("## New repositories\n")
        report.append(f"Tagged `{TOPIC}` on GitHub and added to `{REPOS}`:\n")
        for name, desc in repos:
            report.append(f"- [ ] [{name}](https://github.com/{name}): {desc or '**no description on GitHub: add one, or write it in the YAML**'}")
        report.append("")

    warnings = []
    for u, r, files in broken_links():
        warnings.append(f"- Broken link ({r}): {u} in {', '.join(files)}")
    for f, phrase in stale_posts(today):
        warnings.append(f"- Past post still in the future tense (“{phrase}”): `{f}`")
    gap = homepage_gap()
    if gap:
        year, titles, sel = gap
        warnings.append(
            f"- The homepage shows selected publications from {', '.join(map(str, sel)) or 'no year'}, "
            f"but none of the {len(titles)} from {year} (for example: {'; '.join(titles[:3])}). "
            "Mark one with `selected={true}`?"
        )
    if warnings:
        report.append("## Things to check\n")
        report += warnings
        report.append("")
    if errors:
        report.append("## Sources that could not be read\n")
        report += [f"- {e}" for e in errors]
        report.append("")
    if not report:
        report.append("Nothing new this month.")
    open(args.report, "w", encoding="utf-8").write("\n".join(report) + "\n")
    print("\n".join(report))


if __name__ == "__main__":
    main()
