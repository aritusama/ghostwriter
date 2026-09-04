"""Package mutations and real local-Git fixtures; no model-quality assertions."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate import check_archive, sync_mirrors, validate
from vendor import ROOT, check_pin, check_upstream, digest, git, mappings, rebuild_zip, snapshot, version


class TemporaryFixture(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="ghostwriter-check-")
        self.root = Path(self.temporary.name).resolve()
        assert self.root.is_relative_to(Path(tempfile.gettempdir()).resolve())
        self.addCleanup(self.temporary.cleanup)


class PackageTests(TemporaryFixture):
    def setUp(self):
        super().setUp()
        for directory in ("source", "packages", "docs"):
            shutil.copytree(ROOT / directory, self.root / directory)
        for filename in ("README.md", "CHANGELOG.md", "betterwords.lock.json", "straightwords.lock.json", "technicalwords.lock.json"):
            shutil.copyfile(ROOT / filename, self.root / filename)

    def test_current_package_and_archive_pass(self):
        validate(self.root)
        rebuild_zip(self.root)
        check_archive(self.root)

    def test_stale_module_copy_fails(self):
        path = self.root / "packages/codex-plugin/references/modules/ghostwriter-draft.md"
        path.write_text("stale copy", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "mirror differs"):
            validate(self.root)

    def test_wrong_ghcp_reference_base_fails(self):
        path = self.root / "packages/ghcp/.agents/skills/ghostwriter/SKILL.md"
        path.write_text(path.read_text(encoding="utf-8").replace("./references/", "../../references/"),
                        encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "entry points differ"):
            validate(self.root)

    def test_missing_audit_identity_field_fails_even_when_mirrors_match(self):
        path = self.root / "source/templates/claim-audit-template.md"
        path.write_text(path.read_text(encoding="utf-8").replace('<audit_identity required="true">',
                                                              '<audit_identity required="false">'), encoding="utf-8")
        sync_mirrors(self.root)
        with self.assertRaisesRegex(ValueError, "required template field.*audit_identity"):
            validate(self.root)

    def test_missing_current_verification_field_fails_even_when_mirrors_match(self):
        path = self.root / "source/templates/qa-report-template.md"
        path.write_text(path.read_text(encoding="utf-8").replace('<verification_history required="true">',
                                                              '<verification_history required="false">'), encoding="utf-8")
        sync_mirrors(self.root)
        with self.assertRaisesRegex(ValueError, "required template field.*verification_history"):
            validate(self.root)

    def test_missing_plugin_directory_fails(self):
        path = self.root / "packages/codex-plugin/.codex-plugin/plugin.json"
        document = json.loads(path.read_text(encoding="utf-8"))
        document["skills"] = "./missing"
        path.write_text(json.dumps(document), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Missing declared"):
            validate(self.root)

    def test_line_endings_do_not_change_text_identity(self):
        for destinations in mappings("straightwords").values():
            for relative in destinations:
                path = self.root / relative
                text = path.read_text(encoding="utf-8")
                path.write_bytes(text.replace("\n", "\r\n").encode("utf-8"))
        validate(self.root)

    def test_content_change_invalidates_pin(self):
        path = self.root / "source/core/betterwords.md"
        path.write_bytes(path.read_bytes() + b"\nChanged content\n")
        with self.assertRaisesRegex(ValueError, "pinned copy differs"):
            validate(self.root)

    def test_deprecated_technical_core_fails(self):
        (self.root / "source/core/technical-english.md").write_text("obsolete", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Stale technical-English"):
            validate(self.root)

    def test_working_tree_pin_cannot_be_released(self):
        path = self.root / "betterwords.lock.json"
        lock = json.loads(path.read_text(encoding="utf-8"))
        lock.update(snapshot_kind="working-tree", base_commit=lock.get("base_commit") or lock["commit"],
                    commit=None, tag=None)
        path.write_text(json.dumps(lock), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "unpublished"):
            validate(self.root, release=True)

    def test_lock_requires_all_vendored_files(self):
        path = self.root / "betterwords.lock.json"
        lock = json.loads(path.read_text(encoding="utf-8"))
        del lock["files"]["skills/betterwords/SKILL.md"]
        path.write_text(json.dumps(lock), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "file inventory"):
            validate(self.root)


class VendorGitTests(TemporaryFixture):
    def setUp(self):
        super().setUp()
        self.upstream = self.root / "upstream"
        self.upstream.mkdir()
        for source, destinations in mappings("betterwords").items():
            path = self.upstream / source
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((ROOT / destinations[0]).read_bytes())
        git(self.upstream, "init", "--quiet")
        for key, value in (("user.name", "Package fixture"), ("user.email", "fixture@example.invalid"),
                           ("commit.gpgsign", "false"), ("core.autocrlf", "false"), ("core.hooksPath", ".git/hooks")):
            git(self.upstream, "config", key, value)
        git(self.upstream, "add", ".")
        git(self.upstream, "commit", "--quiet", "-m", "Fixture")
        self.tag = "v" + version((self.upstream / "betterwords.md").read_bytes())
        git(self.upstream, "tag", self.tag)

    def test_exact_release_tag_imports(self):
        files, provenance = snapshot(self.upstream, "betterwords")
        self.assertEqual(provenance["tag"], self.tag)
        self.assertEqual(provenance["snapshot_kind"], "release")
        self.assertEqual(set(files), set(mappings("betterwords")))

    def test_ancestor_tag_is_not_an_exact_release(self):
        (self.upstream / "notes.txt").write_text("later commit", encoding="utf-8")
        git(self.upstream, "add", ".")
        git(self.upstream, "commit", "--quiet", "-m", "Later fixture")
        with self.assertRaisesRegex(ValueError, "not the exact release commit"):
            snapshot(self.upstream, "betterwords")
        _, provenance = snapshot(self.upstream, "betterwords", tag=self.tag)
        self.assertNotEqual(provenance["commit"], git(self.upstream, "rev-parse", "HEAD").decode().strip())

    def test_dirty_import_requires_explicit_working_tree_mode(self):
        path = self.upstream / "betterwords.md"
        path.write_bytes(path.read_bytes() + b"\nLocal change\n")
        with self.assertRaisesRegex(ValueError, "uncommitted"):
            snapshot(self.upstream, "betterwords")
        files, provenance = snapshot(self.upstream, "betterwords", working_tree=True)
        self.assertIsNone(provenance["tag"])
        self.assertIsNone(provenance["commit"])
        self.assertEqual(provenance["base_commit"], git(self.upstream, "rev-parse", "HEAD").decode().strip())
        self.assertEqual(digest(files["betterwords.md"]), digest(path.read_bytes()))

    def test_readonly_upstream_check_detects_retargeted_release_tag(self):
        files, provenance = snapshot(self.upstream, "betterwords")
        for source, destinations in mappings("betterwords").items():
            for destination in destinations:
                path = self.root / destination
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(files[source])
        lock = dict(name="betterwords", source="https://github.com/aritusama/betterwords",
                    source_file="betterwords.md", version=version(files["betterwords.md"]),
                    sha256=digest(files["betterwords.md"]),
                    files={path: digest(data) for path, data in files.items()}, **provenance)
        (self.root / "betterwords.lock.json").write_text(json.dumps(lock), encoding="utf-8")
        check_pin(self.root, "betterwords")
        check_upstream(self.root, self.upstream, "betterwords")
        (self.upstream / "notes.txt").write_text("later commit", encoding="utf-8")
        git(self.upstream, "add", ".")
        git(self.upstream, "commit", "--quiet", "-m", "Later fixture")
        git(self.upstream, "tag", "-f", self.tag)
        with self.assertRaisesRegex(ValueError, "does not resolve"):
            check_upstream(self.root, self.upstream, "betterwords")


if __name__ == "__main__":
    unittest.main()
