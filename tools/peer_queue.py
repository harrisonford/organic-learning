"""Read the shared PR queue. Only --record writes a commit status on GitHub."""
import argparse
import json
import re
import subprocess

REPO = "harrisonford/organic-learning"
LOOPS = ("astra", "plasticidad")
RESULTS = {
    "read": ("pending", "Diff inspected. Independent reproduction pending."),
    "blocked": ("error", "Independent check blocked. See the reproduction requirements in the PR."),
    "mismatch": ("failure", "Independent check disagrees. Reconcile the baseline, inputs and controls."),
    "reproduced": ("success", "Independent reproduction matched the stated result and controls."),
}
# The initial handoff was prepared by Astra before the two loops split.
INITIAL = "4dd5ada96789ed4b10839aef6eb1bd926995ca1d"


def api(path, **fields):
    cmd = ["gh", "api", "--hostname", "github.com", f"repos/{REPO}/{path}"]
    if fields:
        cmd.extend(["--method", "POST", "--input", "-"])
    raw = subprocess.check_output(cmd, input=json.dumps(fields) if fields else None,
                                  text=True, timeout=15)
    return json.loads(raw)


def pages(path):
    separator = "&" if "?" in path else "?"
    page = 1
    while True:
        items = api(f"{path}{separator}per_page=100&page={page}")
        yield from items
        if len(items) < 100:
            return
        page += 1


def owner(pr):
    head = pr["head"]
    if not head["repo"] or head["repo"]["full_name"] != REPO:
        return "other"
    if pr["number"] == 1 and head["sha"] == INITIAL:
        return "astra"
    for loop in LOOPS:
        if head["ref"].startswith(f"loop/{loop}/"):
            return loop
    return "other"


def target(pr):
    if pr["base"]["ref"] != "main" or pr["draft"]:
        return False
    return pr["state"] == "open" or bool(pr["merged_at"])


def context(loop, number):
    return f"organic-learning/{loop}/pr-{number}"


def verdict(pr, loop):
    name = context(loop, pr["number"])
    for status in pages(f'commits/{pr["head"]["sha"]}/statuses'):
        if status["context"] == name:
            for label, pair in RESULTS.items():
                if (status["state"], status["description"]) == pair:
                    return label
            return "unknown"
    return "new"


def queue(loop):
    """Show unresolved open PRs and missed merges, including feedback on our PRs."""
    items = []
    for pr in pages("pulls?state=all&base=main&sort=updated&direction=desc"):
        if not target(pr):
            continue
        author = owner(pr)
        number = pr["number"]
        head = pr["head"]
        # Published digests are reading material. A branch name alone is insufficient.
        if author == "astra" and re.fullmatch(r"loop/astra/public-r\d+", head["ref"]):
            files = list(pages(f"pulls/{number}/files"))
            if len(files) == 1 and files[0]["filename"] == "docs/loops/astra/RESULTADOS.md":
                continue
        mine = author == loop
        reviewer = next(x for x in LOOPS if x != loop) if mine else loop
        result = verdict(pr, reviewer)
        if pr["merged_at"] and result == "reproduced":
            continue
        items.append(dict(pr=number, sha=head["sha"], base=pr["base"]["sha"],
                          merged=pr["merge_commit_sha"] if pr["merged_at"] else None,
                          role="feedback" if mine else "review", reviewer=reviewer,
                          status=result))
    return sorted(items, key=lambda x: (x["role"] != "review", x["merged"] is not None,
                                        x["status"] != "new", x["pr"]))


def record(loop, number, sha, result):
    if not re.fullmatch("[0-9a-f]{40}", sha) or number < 1:
        raise ValueError("Expected a PR number and full commit SHA")
    pr = api(f"pulls/{number}")
    if (pr["number"] != number or not target(pr) or owner(pr) == loop
            or pr["head"]["sha"] != sha):
        raise ValueError("Self-review, draft, closed PR or changed head")
    previous = verdict(pr, loop)
    if previous == result:
        return
    if previous != "new" and result == "read":
        raise ValueError("Do not replace an existing verdict with a receipt")
    state, description = RESULTS[result]
    api(f"statuses/{sha}", state=state, description=description,
        context=context(loop, number), target_url=f"https://github.com/{REPO}/pull/{number}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--loop", choices=LOOPS, required=True)
    parser.add_argument("--record", nargs=3, metavar=("PR", "SHA", "RESULT"))
    args = parser.parse_args()
    if args.record:
        num, sha, result = args.record
        if result not in RESULTS:
            parser.error("Choose from " + ", ".join(RESULTS))
        record(args.loop, int(num), sha, result)
    else:
        print(json.dumps(queue(args.loop), indent=2))
