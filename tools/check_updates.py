# -*- coding: utf-8 -*-
"""Reports what changed in the sources of the course since the last run.

Watches lsernau/grh-lean (the Lean proof) and nasqret/riemann-rev (the reading) through the GitHub CLI:
new commits, new or updated issues, new comments, the pinned commit still being the head or not.
Prints a short report; the run time is stored in tools/state.json (not committed).

Usage:  python tools/check_updates.py            # report and save the new state
        python tools/check_updates.py --no-save  # report only
"""
import io, json, os, re, subprocess, sys, datetime, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state.json")
REPOS = ["lsernau/grh-lean", "nasqret/riemann-rev"]
DEFAULT_SINCE = "2026-12-14T11:00:00Z"   # the last manual check
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"


def gh(path, jq=None):
    cmd = ["gh", "api", path]
    if jq:
        cmd += ["--jq", jq]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, MSYS_NO_PATHCONV="1"))
    if r.returncode != 0:
        return None
    return r.stdout.strip()


ARXIV_QUERY = 'all:"Riemann hypothesis" AND (all:Lean OR all:Alpoge OR all:Alp\u00f6ge OR all:formalization)'


def arxiv_since(since):
    """New arXiv entries (id, date, title) published after `since` (ISO time). Titles only; nothing is read."""
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": ARXIV_QUERY, "sortBy": "submittedDate", "sortOrder": "descending", "max_results": "25"})
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "course-update-check"})
        try:
            text = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
        except Exception:
            import time
            time.sleep(20)  # arXiv answers 429 now and then; one polite retry
            text = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
    except Exception as ex:  # network trouble must not break the check
        return None, str(ex)
    rows = []
    for e in re.findall(r"<entry>(.*?)</entry>", text, re.S):
        pub = re.search(r"<published>(.*?)</published>", e).group(1)
        if pub <= since:
            continue
        ident = re.search(r"<id>(.*?)</id>", e).group(1).rsplit("/", 1)[-1]
        title = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1)).strip()
        rows.append("%s %s %s" % (pub[:10], ident, title[:150]))
    return rows, None


def main():
    save = "--no-save" not in sys.argv
    state = {}
    if os.path.exists(STATE):
        state = json.load(io.open(STATE, encoding="utf-8"))
    since = state.get("since", DEFAULT_SINCE)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    out = ["Updates since %s (UTC), checked %s" % (since, now)]
    changed = False
    for repo in REPOS:
        out.append("== %s ==" % repo)
        info = gh("repos/%s" % repo, '"pushed=\\(.pushed_at) stars=\\(.stargazers_count) forks=\\(.forks_count) open_issues=\\(.open_issues_count)"')
        out.append(info if info else "(could not read repository info)")
        commits = gh("repos/%s/commits?since=%s&per_page=30" % (repo, since),
                     '.[] | "\\(.sha[0:8]) \\(.commit.committer.date[0:16]) \\(.commit.message | split("\\n")[0][0:140])"')
        if commits:
            changed = True
            out.append("NEW COMMITS:\n" + commits)
        issues = gh("repos/%s/issues?state=all&since=%s&per_page=40&sort=updated" % (repo, since),
                    '.[] | "#\\(.number) \\(.state) \\(.created_at[0:10]) \\(.title[0:110]) [\\(.comments) comments, updated \\(.updated_at[0:16])]"')
        if issues:
            changed = True
            out.append("ISSUES CREATED OR UPDATED:\n" + issues)
        comments = gh("repos/%s/issues/comments?since=%s&per_page=40" % (repo, since),
                      '.[] | "#\\(.issue_url | split("/") | last) \\(.created_at[0:16]) \\(.user.login): \\(.body[0:220] | gsub("\\n"; " "))"')
        if comments:
            changed = True
            out.append("NEW COMMENTS:\n" + comments)
    head = gh("repos/lsernau/grh-lean/commits?per_page=1", ".[0].sha")
    if head and head != PIN:
        changed = True
        out.append("!! grh-lean head is no longer the pinned commit: %s (pin %s). Lessons refer to the pin." % (head[:8], PIN[:8]))
    out.append("== arXiv (titles only) ==")
    rows, err = arxiv_since(since)
    if err:
        out.append("(arXiv query failed: %s)" % err)
    elif rows:
        changed = True
        out.append("NEW ON ARXIV:\n" + "\n".join(rows))
    else:
        out.append("nothing new")
    if not changed:
        out.append("NO CHANGES.")
    sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8", "replace"))
    if save:
        json.dump({"since": now}, io.open(STATE, "w", encoding="utf-8"))


if __name__ == "__main__":
    main()
