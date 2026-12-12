from pathlib import Path
import tempfile
import unittest
import json

from jsonschema import Draft202012Validator

EXPECTED = {name + ".schema.json" for name in ("evidence", "model", "experiment", "result", "knowledge")}


def schemas(folder):
    files = {path.name: path for path in folder.glob("*.schema.json")}
    if files.keys() != EXPECTED:
        raise ValueError("unexpected contract inventory")
    return files.values()


class RevisionTest(unittest.TestCase):
    def test_missing(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in EXPECTED - {"model.schema.json"}:
                (Path(folder) / name).touch()
            self.assertRaises(ValueError, schemas, Path(folder))

    def test_contracts(self):
        for path in schemas(Path(__file__).resolve().parents[1] / "contracts"):
            schema = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
            Draft202012Validator.check_schema(schema)
            self.assertEqual(schema["properties"]["source"], {"$ref": "#/$defs/source"})
            source = Draft202012Validator(schema["$defs"]["source"])
            for revision in ["a" * n for n in (39, 40, 41, 63, 64, 65)] + [
                    "a" * 40 + "\n", "a" * 64 + "\n", "a" * 39 + "g", "A" * 64]:
                with self.subTest(path=path.name, revision=revision):
                    self.assertEqual(source.is_valid(dict(repository="clickbytes/example", revision=revision)),
                                     revision in ("a" * 40, "a" * 64))
