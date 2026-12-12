"""Selection stays inside the access boundary, even for indirect links."""
import json
import unittest
from unittest.mock import patch

import lab_fetch as fetch
from lab_scope import allowed, restricted


class LabScopeTests(unittest.TestCase):
    def test_catalog(self):
        names = fetch.catalog()
        scope = json.loads((fetch.ROOT / "registry/public-scope.json").read_bytes())
        self.assertEqual(len(allowed(names, scope, False)), 46)
        self.assertEqual(scope["all_project_count"], len(names))
        self.assertEqual(scope["public_all_project_count"], len(allowed(names, scope, True)))
        self.assertEqual(allowed(names, scope, True), set(names) - {"UUL"})
        self.assertEqual(len(allowed(names, scope, True)), 45)

    def test_validate_scope(self):
        for value in (None, {}, [], "A", [None], [""], ["a/b"], [" "], ["A", "A"], ["A", "a"]):
            with self.subTest(value=value), self.assertRaises(ValueError):
                restricted({"historical_when_unlisted": value})
        for bad in ({}, "x", None):
            with self.assertRaises(ValueError):
                restricted(bad)
        scope = {"historical_when_unlisted": ["Private"]}
        self.assertEqual(allowed(["pRiVaTe", "Other"], scope, True), {"Other"})
        with self.assertRaises(ValueError):
            allowed(["Other", "other"], scope, True)

    def test_filter_before_traversal(self):
        projects = {n: ("test", "test/" + n, n) for n in ("A", "B", "C", "D")}
        links = {n: {"pin": n, "links": deps} for n, deps in
                 (("A", ["b", "D"]), ("B", ["C", "D"]), ("C", []), ("D", []))}
        visible = {"A", "C", "D"}
        def chosen(target, scope):
            return set(fetch.resolve(projects, links, [], "project", target, allowed=scope)[0])
        self.assertEqual(chosen("b", visible), set())
        self.assertEqual(chosen("a", visible), {"A", "D"})
        self.assertEqual(chosen("a", None), set(projects))
        del links["B"]
        self.assertEqual(chosen("a", visible), {"A", "D"})

    def test_git_inspection_disallows_lazy_network_fetch(self):
        with patch.object(fetch.subprocess, "check_output", return_value="") as git:
            fetch.git("status")
            env = git.call_args.kwargs["env"]
            self.assertEqual(env["GIT_ALLOW_PROTOCOL"], "")
            self.assertEqual(env["GIT_NO_LAZY_FETCH"], "1")
            self.assertEqual(env["GIT_OPTIONAL_LOCKS"], "0")
