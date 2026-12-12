"""The page is built whatever a project prints, a model answers or the cache holds.

    python -m unittest scripts/test_compile.py
"""

import json
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compile as C  # noqa: E402

CFG = {"top": 10, "per_project": 3, "per_project_list": 5, "model": ["none"], "title": "t", "intro": "i"}
URL = "https://github.com/clickbytes/p"


def project(raw, name="p", **index):
    d = C.normalise(raw, name, URL.replace("/p", "/" + name))
    d["_index"] = dict({"sha": "abc1234", "generator": C.GENERATOR, "name": name, "url": d["repository"],
                        "description": "", "pushed": "2026-12-04", "stale": False, "read_sha": "abc1234"}, **index)
    return d


def built(projects):
    page = C.page(projects, CFG, False)
    readme = C.splice("# t\n", page, CFG)
    return readme, C.verify(readme, projects)


BROKEN = {
    "nothing": None,
    "a list": [1, 2],
    "no keys": {},
    "claims is null": {"title": "P", "claims": None},
    "claims of the wrong types": {"claims": [None, 3, "x", [], {}]},
    "a claim without status or novelty": {"claims": [{"id": "C-1", "title": "t"}]},
    "a claim without a title": {"claims": [{"id": "C-1", "status": "computed"}]},
    "fields that are lists and objects": {"title": ["a"], "hypothesis": {"x": 1}, "version": [1],
                                           "claims": [{"id": {"a": 1}, "title": ["x"], "status": 3, "path": 7}]},
    "a partial last iteration": {"last_iteration": {"decision": "d"}},
    "a last iteration that is a string": {"last_iteration": "I-0001"},
    "questions of mixed types": {"open_questions": ["one", {"title": "two", "needs": "data"}, None, 4]},
    "pipes, brackets and newlines": {"title": "a | b", "hypothesis": "x\n\n| y |",
                                     "claims": [{"id": "C|1", "title": "t | u\n] v", "status": "computed"}]},
}


class ModelEnvironment(unittest.TestCase):
    def test_summary_and_highlights_filter_credentials_and_rejected_output(self):
        fixture = {"PATH": "fixture-path", "GH_TOKEN": "fixture-gh", "PUSH_TOKEN": "fixture-push",
                   "GITHUB_TOKEN": "fixture-github", "OTHER_API_KEY": "fixture-other",
                   "OPENCODE_API_KEY": "fixture-model"}
        p = project({"title": "Project", "claims": [{"id": "A", "title": "Claim"}]})
        with (tempfile.TemporaryDirectory() as work,
              patch.dict(os.environ, fixture, clear=True),
              patch.object(C.shutil, "which", return_value="opencode"),
              patch.object(C, "HIGHLIGHTS", os.path.join(work, "cache.json")),
              patch.object(C, "log") as log, patch.object(C, "run") as run):
            run.side_effect = [
                C.subprocess.CompletedProcess([], 1, b"fixture-output", b"fixture-stderr"),
                C.subprocess.CompletedProcess([], 0, b"fixture-output", b""),
            ]
            self.assertEqual(C.from_summary(work, {"name": "p", "url": URL}, CFG, True)["source"], "plain")
            self.assertEqual(C.narrative([(1, p, p["claims"][0])], CFG, True), "")
            self.assertEqual(run.call_count, 2)
            for call in run.call_args_list:
                self.assertEqual(call.kwargs["env"], {"PATH": "fixture-path", "OPENCODE_API_KEY": "fixture-model"})
            self.assertEqual(log.call_count, 2)
            self.assertNotIn("fixture-", str(log.call_args_list))

    def test_optional_key_absent_and_model_fallback(self):
        with (patch.dict(os.environ, {"PATH": "fixture-path", "GH_TOKEN": "fixture-gh"}, clear=True),
              patch.object(C.shutil, "which", return_value="opencode"), patch.object(C, "run") as run):
            run.side_effect = [C.subprocess.CompletedProcess([], 0, b"invalid", b""),
                               C.subprocess.CompletedProcess([], 0, b"42", b"")]
            self.assertEqual(C.opencode("prompt", ["first", "second"], json.loads), 42)
            for call in run.call_args_list:
                self.assertEqual(call.kwargs["env"], {"PATH": "fixture-path"})


class Normalise(unittest.TestCase):
    def test_every_broken_input_still_builds_a_page_that_verifies(self):
        for label, raw in BROKEN.items():
            with self.subTest(label):
                readme, wrong = built([project(raw)])
                self.assertEqual(wrong, [], label)
                self.assertIn("](%s)" % URL, readme)

    def test_a_claim_printed_twice_is_kept_once_and_a_shared_id_is_made_distinct(self):
        d = C.normalise({"claims": [{"id": "A", "title": "one"}, {"id": "A", "title": "one"},
                                    {"id": "A", "title": "two"}, {"title": "three"}]}, "p", URL)
        self.assertEqual([c["id"] for c in d["claims"]], ["A", "A (2)", "F-04"])

    def test_overturned_is_computed_from_the_claims(self):
        d = C.normalise({"overturned": ["nope"], "claims": [{"id": "A", "title": "x", "status": "refuted"},
                                                             {"id": "B", "title": "y", "status": "computed"}]}, "p", URL)
        self.assertEqual(d["overturned"], ["A"])

    def test_a_path_that_leaves_the_repository_is_not_linked(self):
        for bad in ("../x.md", "/etc/passwd", "https://example.com/x", "a/../../b", "~/x"):
            d = project({"claims": [{"id": "A", "title": "x", "path": bad}]})
            self.assertEqual(d["claims"][0]["path"], "", bad)
            self.assertEqual(C.link(d, d["claims"][0]), URL)
        d = project({"claims": [{"id": "A", "title": "x", "path": "./.github/x.md"}]})
        self.assertEqual(d["claims"][0]["path"], ".github/x.md")

    def test_a_weight_orders_and_a_weight_that_is_not_a_number_is_dropped(self):
        d = C.normalise({"claims": [{"id": "a", "title": "a", "weight": 2}, {"id": "b", "title": "b", "weight": "9"},
                                    {"id": "c", "title": "c", "weight": 1e9}, {"id": "d", "title": "d", "weight": True},
                                    {"id": "e", "title": "e", "weight": float("nan")}]}, "p", "https://x/p")
        self.assertEqual([c.get("weight") for c in d["claims"]], [2, None, 2, None, None])
        for claim in d["claims"]:
            claim["status"] = "checked"
        self.assertGreater(C.score(d["claims"][0], d), C.score(d["claims"][1], d))

    def test_preliminary_claims_cannot_rank_even_with_novelty_and_weight(self):
        for status in ("open", "reported", "assumed", "withdrawn", "", "unknown"):
            with self.subTest(status=status):
                self.assertIsNone(C.score({"status": status, "novelty": "new", "weight": 2}, {}))
        self.assertIsNotNone(C.score({"status": "refuted"}, {}))

    def test_the_road_the_clues_and_a_claims_place_and_dois_are_kept_and_nothing_else_is(self):
        raw = {"claims": [{"id": "C-1", "title": "t", "status": "computed", "step": "chains", "shown": "laboratory",
                           "cites": ["a2020", None, ["x"]], "dois": ["10.1/x"], "secret": "dropped"}, {"id": "C-2", "title": "u"}],
               "road": {"steps": [{"step": "chains", "shown": ["laboratory"], "claims": ["C-1"]}, "x", {}]},
               "clues": [{"id": "L-1", "title": "c", "certainty": "B", "discriminates": "1", "dois": ["10.1/y"],
                          "other": "dropped"}, {"id": "L-2"}, None]}
        d = C.normalise(raw, "p", URL)
        first, second = d["claims"]
        self.assertEqual((first["step"], first["shown"], first["cites"], first["dois"]),
                         ("chains", "laboratory", ["a2020"], ["10.1/x"]))
        self.assertNotIn("secret", first)
        self.assertNotIn("step", second)
        self.assertEqual(d["road"], {"steps": [{"step": "chains", "shown": ["laboratory"], "claims": ["C-1"]}]})
        self.assertEqual([c["id"] for c in d["clues"]], ["L-1"])
        self.assertEqual(d["clues"][0]["dois"], ["10.1/y"])
        self.assertNotIn("other", d["clues"][0])
        # A project that prints neither is read exactly as before, and the weight is not touched by any of it.
        plain = C.normalise({"claims": [{"id": "C-1", "title": "t"}]}, "p", URL)
        self.assertNotIn("road", plain)
        self.assertNotIn("clues", plain)
        self.assertEqual(C.normalise(d, "p", URL), d)

    def test_normalising_twice_changes_nothing(self):
        once = C.normalise({"title": "P", "claims": [{"id": "A", "title": "x"}, {"id": "A", "title": "y"}],
                            "last_iteration": {"id": "I-1", "decision": "d"}, "source": "summary"}, "p", URL)
        self.assertEqual(C.normalise(once, "p", URL), once)


class Page(unittest.TestCase):
    def test_splice_gives_one_block_whatever_the_readme_held(self):
        block = C.page([project({"title": "P"})], CFG, False)
        for label, readme in {
            "empty": "", "no markers": "# mine\n\ntext\n", "start only": "# mine\n\n%s\nold" % C.START,
            "end only": "# mine\n\n%s\n" % C.END, "twice": "# mine\n\n%s\na\n%s\n%s\nb\n%s\n" % (C.START, C.END, C.START, C.END),
            "out of order": "# mine\n\n%s\n%s\n" % (C.END, C.START),
            "one pair": "# mine\n\n%s\nold\n%s\n\n## after\n" % (C.START, C.END),
        }.items():
            with self.subTest(label):
                new = C.splice(readme, block, CFG)
                self.assertEqual((new.count(C.START), new.count(C.END)), (1, 1))
                self.assertNotIn("old", new)
                if "mine" in readme:
                    self.assertTrue(new.startswith("# mine"))
        self.assertIn("## after", C.splice("# mine\n\n%s\nold\n%s\n\n## after\n" % (C.START, C.END), block, CFG))

    def test_splicing_twice_changes_nothing(self):
        block = C.page([project({"title": "P", "claims": [{"id": "A", "title": "x", "status": "computed"}]})], CFG, False)
        once = C.splice("# mine\n", block, CFG)
        self.assertEqual(C.splice(once, block, CFG), once)

    def test_verify_names_a_project_that_is_missing(self):
        a, b = project({"title": "A"}, "a"), project({"title": "B"}, "b")
        readme = C.splice("", C.page([a], CFG, False), CFG)
        self.assertEqual(C.verify(readme, [a]), [])
        self.assertTrue(any("b is not on the page" in w for w in C.verify(readme, [a, b])))

    def test_an_unread_project_and_a_stale_summary_say_so(self):
        p = {"name": "gone", "url": "https://github.com/clickbytes/gone", "description": "What it is", "pushedAt": ""}
        readme, wrong = built([C.unread(p), project({"source": "summary", "claims": [{"id": "A", "title": "x"}]},
                                                    stale=True, read_sha="0ld5ha0")])
        self.assertEqual(wrong, [])
        self.assertIn("could not be read", readme)
        self.assertIn("What it is", readme)
        self.assertIn("earlier commit (0ld5ha0)", readme)


class Candidates(unittest.TestCase):
    def test_every_project_with_a_finding_is_shown_before_any_gets_a_second(self):
        def project(name, status, novelty, n):
            d = C.normalise({"claims": [{"id": "%s-%d" % (name, i), "title": "t%d" % i, "status": status,
                                         "novelty": novelty} for i in range(n)]}, name, "https://x/" + name)
            d["_index"] = {"name": name, "url": "https://x/" + name}
            return d
        data = [project("strong", "derived", "new", 5), project("modest", "computed", "known", 3),
                project("empty", "derived", "new", 0)]
        top = C.candidates(data, 3, 3)
        self.assertEqual(sorted(p["title"] for _s, p, _c in top), ["modest", "strong", "strong"])
        self.assertEqual([s for s, _p, _c in top], sorted([s for s, _p, _c in top], reverse=True))
        self.assertEqual(len(C.candidates(data, 3, 1)), 1)


class Cache(unittest.TestCase):
    def test_a_cache_file_that_is_not_one_is_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "p.json")
            self.assertIsNone(C.load_cache(path))
            for text in ("", "not json", "[]", "{}", '{"_index": 3}', '{"_index": {"name": "p"}}',
                         '{"_index": {"name": "p", "url": "javascript:x"}}'):
                C.write(path, text)
                self.assertIsNone(C.load_cache(path), text)
            C.write(path, json.dumps({"claims": "x", "_index": {"name": "p", "url": URL, "sha": "s"}}))
            got = C.load_cache(path)
            self.assertEqual((got["claims"], got["_index"]["read_sha"], got["_index"]["stale"]), ([], "s", False))

    def test_the_environment_given_to_a_project_holds_no_credential(self):
        os.environ.update({"GH_TOKEN": "x", "OPENCODE_API_KEY": "x", "MY_SECRET": "x", "HARMLESS": "y"})
        env = C.clean_env()
        for k in ("GH_TOKEN", "GITHUB_TOKEN", "OPENCODE_API_KEY", "MY_SECRET"):
            self.assertNotIn(k, env)
        self.assertEqual(env["HARMLESS"], "y")


class ReadProject(unittest.TestCase):
    """read_project with the network and the model replaced: what the cache does when a model does not answer."""

    P = {"name": "p", "url": URL, "description": "What it is", "pushedAt": "2026-12-04T00:00:00Z"}

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.saved = {n: getattr(C, n) for n in ("CACHE", "head", "clone", "from_records", "from_summary")}
        C.CACHE = self.tmp.name
        C.clone = lambda owner, name, into: os.makedirs(into)
        C.from_records = lambda work: None
        self.sha, self.answers, self.calls = "sha-one", True, 0
        C.head = lambda owner, name: self.sha

        def summary(work, p, cfg, use_llm):
            self.calls += 1
            if use_llm and self.answers:
                return {"source": "summary", "title": "P", "claims": [{"id": "A", "title": "found at " + self.sha}]}
            return {"source": "plain", "hypothesis": p["description"]}
        C.from_summary = summary

    def tearDown(self):
        for n, v in self.saved.items():
            setattr(C, n, v)
        self.tmp.cleanup()

    def read(self, llm=True):
        return C.read_project(self.P, {"owner": "clickbytes"}, False, llm)

    def test_a_summary_is_cached_until_the_project_moves(self):
        self.assertEqual(self.read()["source"], "summary")
        self.read()
        self.assertEqual(self.calls, 1)
        self.sha = "sha-two"
        self.assertEqual(self.read()["claims"][0]["title"], "found at sha-two")
        self.assertEqual(self.calls, 2)

    def test_when_no_model_answers_the_earlier_summary_stays_marked_and_is_asked_again(self):
        self.read()
        self.sha, self.answers = "sha-two", False
        kept = self.read()
        self.assertEqual((kept["source"], kept["claims"][0]["title"]), ("summary", "found at sha-one"))
        self.assertEqual((kept["_index"]["stale"], kept["_index"]["read_sha"], kept["_index"]["sha"]),
                         (True, "sha-one", "sha-two"))
        self.assertEqual(self.read()["_index"]["read_sha"], "sha-one")     # asked again, still no answer
        self.assertEqual(self.calls, 3)
        self.answers = True
        fresh = self.read()
        self.assertEqual((fresh["claims"][0]["title"], fresh["_index"]["stale"]), ("found at sha-two", False))
        self.read()
        self.assertEqual(self.calls, 4)                                    # settled: from the cache

    def test_a_plain_entry_is_asked_again_only_when_a_model_may_be_called(self):
        self.answers = False
        self.assertEqual(self.read()["source"], "plain")
        self.read(llm=False)
        self.assertEqual(self.calls, 1)
        self.read()
        self.assertEqual(self.calls, 2)

    def test_what_is_cached_is_what_is_returned(self):
        got = self.read()
        self.assertEqual(C.load_cache(os.path.join(self.tmp.name, "p.json")), got)


if __name__ == "__main__":
    unittest.main()
