"""Check package structure and frozen-evidence fields; editorial judgments remain manual."""
from __future__ import annotations

import argparse
import json
import re
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

from vendor import NAMES, ROOT, check_pin, inside, normalized, rebuild_zip


def require(condition: bool, message: str):
    if not condition:
        raise ValueError(message)


def mirror_pairs(root: Path):
    for source in sorted((root / "source").rglob("*.md")):
        relative = source.relative_to(root / "source")
        for package in ("packages/codex-plugin/references", "packages/ghcp/.agents/skills/ghostwriter/references"):
            yield source, root / package / relative
    for package in ("packages/codex-plugin/references", "packages/ghcp/.agents/skills/ghostwriter/references"):
        yield root / "docs/integrations.md", root / package / "integrations.md"


def sync_mirrors(root: Path):
    for source, destination in mirror_pairs(root):
        destination = inside(root, destination.relative_to(root).as_posix())
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(normalized(source.read_bytes()))
    # GHCP keeps references inside the skill; Codex shares them at plugin level.
    codex = root / "packages/codex-plugin/skills/ghostwriter/SKILL.md"
    ghcp = root / "packages/ghcp/.agents/skills/ghostwriter/SKILL.md"
    ghcp.write_text(codex.read_text(encoding="utf-8").replace("../../references/", "./references/"),
                    encoding="utf-8", newline="\n")


def check_archive(root: Path):
    package = root / "packages/ghcp"
    expected = {p.relative_to(package).as_posix(): normalized(p.read_bytes())
                for p in package.rglob("*") if p.is_file()}
    with zipfile.ZipFile(root / "dist/GHCP Ghostwriter.zip") as archive:
        names = [info.filename for info in archive.infolist() if not info.is_dir()]
        require(len(names) == len(set(names)) and set(names) == set(expected), "GHCP archive file inventory differs")
        for name, data in expected.items():
            require(archive.read(name) == data, f"GHCP archive copy differs: {name}")


def validate(root: Path = ROOT, *, release: bool = False):
    root = root.resolve()
    for name in NAMES:
        check_pin(root, name, release=release)
    pairs = list(mirror_pairs(root))
    require(bool(pairs), "No source files found")
    for source, destination in pairs:
        require(source.is_file() and destination.is_file(), f"Missing package mirror: {destination.relative_to(root)}")
        require(normalized(source.read_bytes()) == normalized(destination.read_bytes()),
                f"Package mirror differs: {destination.relative_to(root)}")
    expected_refs = {source.relative_to(root / "source").as_posix()
                     for source in (root / "source").rglob("*.md")} | {"integrations.md"}
    for directory in ("packages/codex-plugin/references", "packages/ghcp/.agents/skills/ghostwriter/references"):
        actual = {p.relative_to(root / directory).as_posix() for p in (root / directory).rglob("*") if p.is_file()}
        require(actual == expected_refs, f"Missing or stale reference files in {directory}")

    codex_root = root / "packages/codex-plugin"
    manifest = json.loads((codex_root / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
    require(manifest.get("name") == "ghostwriter", "Invalid plugin name")
    require(re.fullmatch(r"\d+\.\d+\.\d+", manifest.get("version", "")) is not None, "Invalid plugin version")
    require(isinstance(manifest.get("skills"), str) and bool(manifest["skills"]), "Missing plugin skills path")
    skills = inside(codex_root, manifest["skills"])
    require(skills.is_dir(), "Missing declared plugin skills directory")
    expected_skills = {"ghostwriter", *NAMES}
    for directory in (skills, root / "packages/ghcp/.agents/skills"):
        require({p.name for p in directory.iterdir() if p.is_dir()} == expected_skills,
                f"Skill inventory differs: {directory.relative_to(root)}")
        for name in expected_skills:
            skill_file = directory / name / "SKILL.md"
            require(skill_file.is_file(), f"Missing SKILL.md: {skill_file.relative_to(root)}")
            skill = skill_file.read_text(encoding="utf-8")
            require(skill.startswith("---\n") and "\n---\n" in skill[4:], f"Invalid frontmatter: {skill_file}")
            frontmatter = skill.split("---", 2)[1]
            require(re.search(rf"^name: {name}$", frontmatter, re.MULTILINE) is not None, f"Invalid skill name: {name}")
            require(re.search(r"^description: \S.+$", frontmatter, re.MULTILINE) is not None,
                    f"Missing skill description: {name}")
    codex_skill = (skills / "ghostwriter/SKILL.md").read_text(encoding="utf-8")
    ghcp_skill = (root / "packages/ghcp/.agents/skills/ghostwriter/SKILL.md").read_text(encoding="utf-8")
    require(ghcp_skill == codex_skill.replace("../../references/", "./references/"), "Ghostwriter entry points differ")

    # Required machine-readable template slots establish report structure only.
    template_fields = {
        "claim-audit-template.md": ("applies_to", "audit_identity", "final_verification_status"),
        "qa-report-template.md": ("task_completion", "verification_history", "human_signoff", "finalization"),
        "revision-brief-template.md": ("audit_manifest", "rewrite_contract"),
    }
    for filename, fields in template_fields.items():
        text = (root / "source/templates" / filename).read_text(encoding="utf-8")
        for field in fields:
            opening = rf'<!-- <{field}\b[^>]*\brequired="true"[^>]*> -->'
            require(len(re.findall(opening, text)) == 1 and text.count(f"<!-- </{field}> -->") == 1,
                    f"Missing or duplicate required template field: {filename} {field}")

    known_instructions = {p.stem for p in (root / "source").rglob("*.md")}
    docs = list((root / "source").rglob("*.md")) + list((root / "packages").rglob("*.md"))
    docs += [root / "README.md", root / "docs/integrations.md"]
    for document in docs:
        text = document.read_text(encoding="utf-8")
        for reference in re.findall(r"\x60((?:ghostwriter-[\w-]+|[\w-]+-template)(?:\.md)?)\x60", text):
            stem = reference.removesuffix(".md")
            require(stem in known_instructions, f"Unknown instruction reference in {document.relative_to(root)}: {reference}")
        targets = re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text)
        targets += re.findall(r"\x60((?:\./|\.\./)[^\x60]+)\x60", text)
        for target in targets:
            target = target.strip().strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            path = (document.parent / unquote(parsed.path)).resolve()
            require(path.is_relative_to(root) and path.exists(),
                    f"Broken local reference in {document.relative_to(root)}: {target}")
    return len(pairs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync", action="store_true", help="Refresh source mirrors and the GHCP entry point")
    parser.add_argument("--release", action="store_true", help="Reject unpublished vendor snapshots")
    parser.add_argument("--check-ghcp-zip", action="store_true")
    parser.add_argument("--rebuild-ghcp-zip", action="store_true")
    args = parser.parse_args()
    try:
        if args.sync:
            sync_mirrors(ROOT)
        comparisons = validate(release=args.release)
        if args.rebuild_ghcp_zip:
            rebuild_zip(ROOT)
        if args.check_ghcp_zip or args.rebuild_ghcp_zip:
            check_archive(ROOT)
    except (ValueError, OSError, KeyError, TypeError, zipfile.BadZipFile) as error:
        raise SystemExit(str(error)) from error
    print(f"Ghostwriter package validation passed: {comparisons} source mirrors, vendor pins, references, manifests, and template fields. Editorial behavior not evaluated.")
