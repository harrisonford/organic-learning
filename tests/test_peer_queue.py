from unittest.mock import Mock

import pytest

from tools import peer_queue as q


def pull(n=4, ref="loop/plasticidad/precision", sha="a"*40, merged=False):
    return dict(number=n, state="closed" if merged else "open", draft=False,
                merged_at="yesterday" if merged else None, merge_commit_sha="b"*40,
                head=dict(sha=sha, ref=ref, repo=dict(full_name=q.REPO)),
                base=dict(ref="main", sha="c"*40))


def test_reciprocal_and_missed_merges(monkeypatch):
    prs = [pull(1, "loop/plasticidad/diagnostico", q.INITIAL, True), pull(4), pull(5, merged=True)]
    monkeypatch.setattr(q, "api", lambda path: prs if path.startswith("pulls?") else [])
    assert [(p["pr"], p["role"]) for p in q.queue("astra")] == [
        (4, "review"), (5, "review"), (1, "feedback"), (1, "feedback")]
    assert q.queue("plasticidad")[0]["pr"] == 1


def test_drafts_and_abandoned_prs(monkeypatch):
    prs = [dict(pull(), draft=True), dict(pull(), state="closed")]
    monkeypatch.setattr(q, "api", lambda path: prs)
    assert q.queue("astra") == []


def test_branch_name_cannot_hide_code(monkeypatch):
    def api(path):
        if path.startswith("pulls?"):
            return [pull(2, "loop/astra/public-r88"), pull(3, "loop/astra/public-r89")]
        if "/files?" in path:
            files = [dict(filename="docs/loops/astra/RESULTADOS.md")]
            return files if "/2/" in path else files + [dict(filename="extra.py")]
        return []
    monkeypatch.setattr(q, "api", api)
    assert [r["pr"] for r in q.queue("plasticidad")] == [3]


@pytest.mark.parametrize("loop,sha", [("plasticidad", "a"*40), ("astra", "d"*40)])
def test_no_write_on_self_or_stale(monkeypatch, loop, sha):
    mock = Mock(return_value=pull())
    monkeypatch.setattr(q, "api", mock)
    with pytest.raises(ValueError):
        q.record(loop, 4, sha, "reproduced")
    mock.assert_called_once_with("pulls/4")


def test_status_bound_to_commit_reviewer_and_pr(monkeypatch):
    posts = {}

    def api(path, **fields):
        if path == "pulls/4":
            return pull()
        if fields:
            posts.setdefault(path, []).append(fields)
        else:
            return posts.get("statuses/" + path.split("/")[1], [])

    monkeypatch.setattr(q, "api", api)
    q.record("astra", 4, "a"*40, "reproduced")
    q.record("astra", 4, "a"*40, "reproduced")
    assert len(posts["statuses/" + "a"*40]) == 1
    assert q.verdict(pull(), "astra") == "reproduced"
    assert q.verdict(pull(5), "astra") == "new"
    assert q.verdict(pull(), "plasticidad") == "new"
    assert q.verdict(pull(sha="d"*40), "astra") == "new"


def test_pagination(monkeypatch):
    mock = Mock(side_effect=[list(range(100)), [100]])
    monkeypatch.setattr(q, "api", mock)
    assert list(q.pages("pulls?state=all")) == list(range(101))
    assert mock.call_args.args[0].endswith("&page=2")


@pytest.mark.parametrize("author", q.LOOPS)
def test_each_agent_has_two_distinct_peers(monkeypatch, author):
    pr = pull(ref=f"loop/{author}/novel")
    monkeypatch.setattr(q, "api", lambda path: [pr] if path.startswith("pulls?") else pr if path == "pulls/4" else [])
    peers = set(q.LOOPS) - {author}
    rows = q.queue(author)
    assert len(rows) == 2
    assert {r["reviewer"] for r in rows} == peers
    for peer in peers:
        row, = q.queue(peer)
        assert (row["role"], row["author"], row["reviewer"]) == ("review", author, peer)
    with pytest.raises(ValueError):
        q.record(author, 4, "a"*40, "read")


def test_conflicting_reviews_survive_merge_and_follow_head(monkeypatch):
    pr = pull(ref="loop/fable/probe")
    def review(loop, status):
        state, desc = q.RESULTS[status]
        return dict(context=q.context(loop, 4), state=state, description=desc)
    def api(path):
        if path.startswith("pulls?"):
            return [pr]
        if "a"*40 in path:
            return [review("astra", "reproduced"), review("plasticidad", "mismatch"),
                    review("plasticidad", "read")]
        return []
    monkeypatch.setattr(q, "api", api)
    assert [(r["reviewer"], r["status"]) for r in q.queue("fable")] == [
        ("plasticidad", "mismatch"), ("astra", "reproduced")]
    pr["merged_at"] = "today"
    assert [r["status"] for r in q.queue("fable")] == ["mismatch"]
    assert q.queue("astra")[0]["disputed"] is True
    pr["head"]["sha"] = "e"*40
    assert [r["status"] for r in q.queue("fable")] == ["new", "new"]
