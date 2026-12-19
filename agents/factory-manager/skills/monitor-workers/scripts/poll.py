#!/usr/bin/env python3
"""Report GitHub changes the factory manager should act on, and nothing else.

Compares the repository's ready issues, open PRs, and human feedback against
the last committed snapshot and prints the differences. Each run saves the
snapshot it printed; `--commit` records that snapshot as handled without
fetching again, so a change that arrived after the printout is reported next
time instead of being lost. Comments carrying the worker marker are skipped.
"""
import argparse
import json
import subprocess
from pathlib import Path

LABEL = "ready-for-factory"
BODY_LIMIT = 300
MARKER = "<!-- factory-worker -->"  # workers end every GitHub comment with this


def gh(*args: str) -> str:
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def api(path: str, jq: str) -> list[dict]:
    out = gh("api", "--paginate", path, "--jq", jq)
    return [json.loads(line) for line in out.splitlines() if line.strip()]


def checks_summary(rollup: list[dict]) -> str:
    states = [(c.get("conclusion") or c.get("state") or "").upper() for c in rollup]
    if not states:
        return "none"
    if any(s in ("FAILURE", "ERROR", "TIMED_OUT", "CANCELLED", "ACTION_REQUIRED") for s in states):
        return "failing"
    if any(s in ("", "PENDING", "QUEUED", "IN_PROGRESS", "EXPECTED") for s in states):
        return "pending"
    return "passing"


COMMENT_JQ = (
    '.[] | select(.user.type != "Bot") | '
    "{id, user: .user.login, body, at: .updated_at, url: .html_url}"
)
REVIEW_JQ = (
    '.[] | select(.user.type != "Bot" and .state != "PENDING") | '
    "{id, user: .user.login, body, state, at: .submitted_at, url: .html_url}"
)


def feedback(repo: str, number: int, label: str, is_pr: bool) -> dict[str, dict]:
    sources = [("discussion", f"repos/{repo}/issues/{number}/comments?per_page=100", COMMENT_JQ)]
    if is_pr:
        sources += [
            ("inline", f"repos/{repo}/pulls/{number}/comments?per_page=100", COMMENT_JQ),
            ("review", f"repos/{repo}/pulls/{number}/reviews?per_page=100", REVIEW_JQ),
        ]
    found: dict[str, dict] = {}
    for kind, path, jq in sources:
        for item in api(path, jq):
            body = item["body"] or ""
            if MARKER in body:
                continue
            item["body"] = body[:BODY_LIMIT]
            found[f"{kind}:{item['id']}"] = {"on": label, "kind": kind, **item}
    return found


def snapshot(repo: str, previous: dict) -> dict:
    issues = {
        str(i["number"]): i
        for i in api(
            f"repos/{repo}/issues?state=open&labels={LABEL}&per_page=100",
            '.[] | select(has("pull_request") | not) | '
            "{number, title, at: .updated_at, labels: [.labels[].name], url: .html_url}",
        )
    }
    prs: dict[str, dict] = {}
    for p in json.loads(
        gh(
            "pr", "list", "--repo", repo, "--state", "open", "--limit", "100", "--json",
            "number,title,url,headRefOid,baseRefName,isDraft,labels,mergeable,statusCheckRollup",
        )
    ):
        old = previous.get("prs", {}).get(str(p["number"]), {})
        mergeable = p["mergeable"]
        # GitHub reports UNKNOWN while it recomputes; keep the last real answer.
        if mergeable == "UNKNOWN":
            mergeable = old.get("mergeable", mergeable)
        prs[str(p["number"])] = {
            "number": p["number"],
            "title": p["title"],
            "url": p["url"],
            "head": p["headRefOid"],
            "base": p["baseRefName"],
            "draft": p["isDraft"],
            "labels": sorted(label["name"] for label in p["labels"]),
            "mergeable": mergeable,
            "checks": checks_summary(p["statusCheckRollup"]),
        }
    feed: dict[str, dict] = {}
    for number, pr in prs.items():
        feed.update(feedback(repo, pr["number"], f"PR #{number}", True))
    for number in issues:
        feed.update(feedback(repo, int(number), f"issue #{number}", False))
    return {"issues": issues, "prs": prs, "feedback": feed}


def diff(old: dict, new: dict) -> list[dict]:
    changes: list[dict] = []
    for number, issue in new["issues"].items():
        before = old.get("issues", {}).get(number)
        if before is None:
            changes.append({"type": "issue-ready", **issue})
        elif before["at"] != issue["at"]:
            changes.append({"type": "issue-updated", **issue})
    for number, issue in old.get("issues", {}).items():
        if number not in new["issues"]:
            changes.append({"type": "issue-not-ready", "number": issue["number"], "url": issue["url"]})
    for number, pr in new["prs"].items():
        before = old.get("prs", {}).get(number)
        if before is None:
            changes.append({"type": "pr-open", **pr})
            continue
        # A field absent from an older snapshot is new, not changed.
        moved = {k: [before[k], v] for k, v in pr.items() if k in before and before[k] != v}
        if moved:
            changes.append({"type": "pr-changed", "number": pr["number"], "url": pr["url"], "changed": moved})
    for number, pr in old.get("prs", {}).items():
        if number not in new["prs"]:
            changes.append({"type": "pr-closed", "number": pr["number"], "url": pr["url"]})
    for key, item in new["feedback"].items():
        before = old.get("feedback", {}).get(key)
        if before is None or before["at"] != item["at"]:
            changes.append({"type": "feedback", "edited": before is not None, **item})
    return changes


def save(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=1) + "\n")
    tmp.replace(path)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", help="OWNER/REPO; defaults to the current directory's repository")
    parser.add_argument("--state", default=".factory-manager/poll-state.json")
    parser.add_argument("--commit", action="store_true", help="record the last printed snapshot as handled")
    args = parser.parse_args()

    state = Path(args.state)
    pending = state.with_suffix(".pending")
    if args.commit and pending.exists():
        pending.replace(state)
        return

    repo = args.repo or gh("repo", "view", "--json", "nameWithOwner", "--jq", ".nameWithOwner").strip()
    old = json.loads(state.read_text()) if state.exists() else {}
    new = snapshot(repo, old)
    if args.commit:
        save(state, new)
        return
    save(pending, new)
    changes = diff(old, new)
    if changes:
        print(json.dumps({"repo": repo, "first_run": not old, "changes": changes}, indent=1))
    else:
        print("no changes")


if __name__ == "__main__":
    main()
