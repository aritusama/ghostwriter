"""Sync pinned editorial files; no network access or editorial scoring."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import zipfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("betterwords", "straightwords", "technicalwords")
STALE_TECHNICAL_PATHS = (
    "source/core/technical-english.md",
    "packages/codex-plugin/references/core/technical-english.md",
    "packages/ghcp/.agents/skills/ghostwriter/references/core/technical-english.md",
    "packages/codex-plugin/skills/simplified-technical-english",
    "packages/ghcp/.agents/skills/simplified-technical-english",
)


def normalized(data: bytes) -> bytes:
    return data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")


def digest(data: bytes) -> str:
    return hashlib.sha256(normalized(data)).hexdigest()


def version(data: bytes) -> str:
    match = re.search(rb"^Version (\d+\.\d+\.\d+)\. Last updated", normalized(data), re.MULTILINE)
    if not match:
        raise ValueError("Missing semantic version in upstream rule file")
    return match[1].decode()


def mappings(name: str) -> dict[str, list[str]]:
    core = f"{name}.md"
    codex = "packages/codex-plugin"
    ghcp = "packages/ghcp/.agents/skills"
    result = {core: [
        f"source/core/{core}", f"{codex}/references/core/{core}",
        f"{ghcp}/ghostwriter/references/core/{core}", f"{ghcp}/{name}/references/{core}",
    ]}
    skill = f"skills/{name}/SKILL.md"
    result[skill] = [f"{ghcp}/{name}/SKILL.md"]
    if name in ("betterwords", "technicalwords"):
        result[core].append(f"{codex}/skills/{name}/references/{core}")
        result[skill].append(f"{codex}/skills/{name}/SKILL.md")
    extras = ("editorial-examples.md",) if name == "betterwords" else (
        ("asd-ste100-review.md",) if name == "technicalwords" else ()
    )
    for filename in extras:
        result[f"skills/{name}/references/{filename}"] = [
            f"{codex}/skills/{name}/references/{filename}", f"{ghcp}/{name}/references/{filename}",
        ]
    if name == "technicalwords":
        result[f"skills/{name}/agents/openai.yaml"] = [f"{codex}/skills/{name}/agents/openai.yaml"]
    return result


def inside(root: Path, relative: str) -> Path:
    target = (root / relative).resolve()
    if not target.is_relative_to(root.resolve()):
        raise ValueError(f"Path escapes target root: {relative}")
    return target


def git(repo: Path, *arguments: str) -> bytes:
    result = subprocess.run(["git", "-C", str(repo), *arguments], capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr.decode("utf-8", errors="replace").strip() or "Git command failed")
    return result.stdout


def check_pin(root: Path, name: str, *, release: bool = False) -> dict:
    if name == "technicalwords":
        for relative in STALE_TECHNICAL_PATHS:
            if (root / relative).exists():
                raise ValueError(f"Stale technical-English path remains: {relative}")
    lock = json.loads((root / f"{name}.lock.json").read_text(encoding="utf-8-sig"))
    expected = mappings(name)
    if lock.get("name") != name or lock.get("source_file") != f"{name}.md":
        raise ValueError(f"{name}: invalid lock identity")
    if lock.get("source") != f"https://github.com/aritusama/{name}":
        raise ValueError(f"{name}: unexpected upstream source")
    if set(lock.get("files", {})) != set(expected):
        raise ValueError(f"{name}: locked file inventory differs from vendor mappings")
    kind = lock.get("snapshot_kind")
    if kind == "release":
        if lock.get("tag") != f"v{lock['version']}" or not re.fullmatch(r"[0-9a-f]{40}", lock.get("commit", "")):
            raise ValueError(f"{name}: release pin needs an exact version tag and commit")
    elif kind == "working-tree":
        if release:
            raise ValueError(f"{name}: unpublished working-tree snapshot cannot pass release validation")
        if lock.get("tag") is not None or lock.get("commit") is not None:
            raise ValueError(f"{name}: working-tree snapshot must not claim a released tag or commit")
        if not re.fullmatch(r"[0-9a-f]{40}", lock.get("base_commit", "")):
            raise ValueError(f"{name}: working-tree snapshot needs its base commit")
    else:
        raise ValueError(f"{name}: unknown snapshot kind")
    for source, destinations in expected.items():
        wanted = lock["files"][source]
        if not isinstance(wanted, str) or not re.fullmatch(r"[0-9a-f]{64}", wanted):
            raise ValueError(f"{name}: invalid hash for {source}")
        for destination in destinations:
            path = inside(root, destination)
            if not path.is_file() or digest(path.read_bytes()) != wanted:
                raise ValueError(f"{name}: pinned copy differs or is missing: {destination}")
    core = (root / f"source/core/{name}.md").read_bytes()
    if lock.get("sha256") != digest(core) or lock.get("version") != version(core):
        raise ValueError(f"{name}: core version or digest disagrees with lock")
    return lock


def snapshot(upstream: Path, name: str, *, working_tree: bool = False, tag: str | None = None):
    if working_tree and tag:
        raise ValueError("Choose an exact release tag or an explicit working-tree snapshot")
    head = git(upstream, "rev-parse", "HEAD").decode().strip()
    if working_tree:
        files = {path: normalized(inside(upstream, path).read_bytes()) for path in mappings(name)}
        return files, {"snapshot_kind": "working-tree", "tag": None, "commit": None, "base_commit": head}
    if git(upstream, "status", "--porcelain"):
        raise ValueError("Upstream has uncommitted changes; use --working-tree only for an authorized unpublished snapshot")
    ref = f"refs/tags/{tag}" if tag else "HEAD"
    commit = git(upstream, "rev-parse", f"{ref}^{{commit}}").decode().strip()
    files = {path: normalized(git(upstream, "show", f"{commit}:{path}")) for path in mappings(name)}
    exact_tag = f"v{version(files[f'{name}.md'])}"
    if tag and tag != exact_tag:
        raise ValueError("Requested tag does not match the rule-file version")
    tagged_commit = git(upstream, "rev-parse", f"refs/tags/{exact_tag}^{{commit}}").decode().strip()
    if tagged_commit != commit:
        raise ValueError("Upstream ref is not the exact release commit; specify --tag explicitly")
    return files, {"snapshot_kind": "release", "tag": exact_tag, "commit": commit}


def check_upstream(root: Path, upstream: Path, name: str) -> None:
    lock = check_pin(root, name)
    if lock["snapshot_kind"] == "release":
        commit = git(upstream, "rev-parse", f"refs/tags/{lock['tag']}^{{commit}}").decode().strip()
        if commit != lock["commit"]:
            raise ValueError(f"{name}: exact pinned tag does not resolve to locked commit")
        files = {path: git(upstream, "show", f"{commit}:{path}") for path in mappings(name)}
    else:
        files = {path: inside(upstream, path).read_bytes() for path in mappings(name)}
        if git(upstream, "rev-parse", "HEAD").decode().strip() != lock["base_commit"]:
            raise ValueError(f"{name}: working-tree base commit changed")
    for path, data in files.items():
        if digest(data) != lock["files"][path]:
            raise ValueError(f"{name}: upstream pin content differs: {path}")
    tags = git(upstream, "tag", "--list", "v*").decode().splitlines()
    releases = sorted((tag for tag in tags if re.fullmatch(r"v\d+\.\d+\.\d+", tag)),
                      key=lambda tag: tuple(map(int, tag[1:].split("."))))
    latest = releases[-1] if releases else "none"
    print(f"{name}: upstream pin verified; newest locally available release tag: {latest}. No fetch or update performed.")


def cache_root(root: Path, explicit: str | None) -> Path:
    if explicit:
        path = Path(explicit).resolve()
    else:
        codex_home = Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex")))
        manifest = json.loads((root / "packages/codex-plugin/.codex-plugin/plugin.json").read_text(encoding="utf-8"))
        path = (codex_home / "plugins/cache/local-ghostwriter/ghostwriter" / manifest["version"]).resolve()
    if not path.is_dir():
        raise ValueError(f"Installed Codex cache not found: {path}")
    return path


def rebuild_zip(root: Path) -> Path:
    destination = inside(root, "dist/GHCP Ghostwriter.zip")
    destination.parent.mkdir(parents=True, exist_ok=True)
    package = root / "packages/ghcp"
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(package.rglob("*")):
            if path.is_file():
                archive.writestr(path.relative_to(package).as_posix(), normalized(path.read_bytes()))
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", choices=NAMES)
    parser.add_argument("--upstream-path", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Check bundled pin without an upstream checkout")
    mode.add_argument("--check-upstream", action="store_true", help="Verify pin against local Git and report local release tags")
    mode.add_argument("--working-tree", action="store_true", help="Explicitly import an unpublished content-hashed snapshot")
    parser.add_argument("--tag", help="Exact vX.Y.Z release tag to import instead of HEAD")
    parser.add_argument("--sync-codex-cache", action="store_true")
    parser.add_argument("--codex-cache-path")
    parser.add_argument("--rebuild-ghcp-zip", action="store_true")
    args = parser.parse_args()
    if (args.check or args.check_upstream) and (args.sync_codex_cache or args.rebuild_ghcp_zip or args.tag):
        parser.error("Read-only checks cannot be combined with sync, archive, or tag-selection options")
    upstream = args.upstream_path or ROOT.parent / args.name
    if args.check:
        lock = check_pin(ROOT, args.name)
        print(f"{args.name}: bundled pin passed ({lock['snapshot_kind']} {lock['version']}); upstream not consulted")
        return
    if args.check_upstream:
        check_upstream(ROOT, upstream, args.name)
        return
    files, provenance = snapshot(upstream, args.name, working_tree=args.working_tree, tag=args.tag)
    cached = cache_root(ROOT, args.codex_cache_path) if args.sync_codex_cache else None
    if args.name == "technicalwords":
        for relative in STALE_TECHNICAL_PATHS:
            prefix = "packages/codex-plugin/"
            if (ROOT / relative).exists() or (cached and relative.startswith(prefix)
                                             and (cached / relative.removeprefix(prefix)).exists()):
                raise ValueError(f"Stale technical-English path remains: {relative}")
    writes = []
    for source, destinations in mappings(args.name).items():
        for relative in destinations:
            writes.append((inside(ROOT, relative), files[source]))
            prefix = "packages/codex-plugin/"
            if cached and relative.startswith(prefix):
                writes.append((inside(cached, relative.removeprefix(prefix)), files[source]))
    for path, data in writes:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    core = files[f"{args.name}.md"]
    lock = {
        "name": args.name, "source": f"https://github.com/aritusama/{args.name}",
        **provenance, "version": version(core), "sha256": digest(core),
        "source_file": f"{args.name}.md", "files": {p: digest(data) for p, data in files.items()},
        "hash_format": "UTF-8 without BOM, LF line endings", "synced_at": date.today().isoformat(),
        "policy": "Standalone repository is authoritative. Release pins use exact tags; unpublished snapshots record a base commit and content hashes. Never edit bundled copies directly.",
    }
    (ROOT / f"{args.name}.lock.json").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8", newline="\n")
    check_pin(ROOT, args.name)
    if args.rebuild_ghcp_zip:
        print(f"Rebuilt {rebuild_zip(ROOT)}")
    print(f"Synced {args.name} {lock['version']} ({lock['snapshot_kind']})")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise SystemExit(str(error)) from error
