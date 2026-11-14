"""스킬 패키지와 공유 자료를 복사하는 두 셸 진입점의 공통 구현(Python 3.11+)."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import sys
import tomllib


def safe_path(path):
    """존재하는 조상을 먼저 확인하며 링크·junction을 통과하지 않습니다."""
    path = Path(os.path.abspath(path))
    for part in [*reversed(path.parents), path]:
        try:
            attributes = part.lstat()
        except FileNotFoundError:
            continue
        if part.is_symlink() or getattr(attributes, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400):
            raise ValueError(f"링크 경로 거부: {part}")
    return path


def tree_files(root):
    safe_path(root)
    for base, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in {".git", ".claude", "__pycache__"})
        for name in dirs + sorted(files):
            safe_path(Path(base) / name)
        for name in sorted(files):
            yield Path(base) / name


def checked_name(name):
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", name):
        raise ValueError(f"잘못된 관리 대상 이름: {name!r}")
    return name


def read_managed(codex):
    names = set()
    manifest = safe_path(codex / "install-codex-skills.manifest.json")
    if manifest.exists():
        data = json.loads(manifest.read_text(encoding="utf-8-sig"))
        values = data.get("managedNames", data.get("skillNames", []))
        if not isinstance(values, list):
            raise ValueError("관리 대상 목록 형식 오류")
        names.update(checked_name(name) for name in values)
    legacy = safe_path(codex / "install-codex-skills.manifest.txt")
    if legacy.exists():
        names.update(checked_name(line.strip()) for line in legacy.read_text(encoding="utf-8").splitlines() if line.strip())
    return names


def config_text(existing, skills_root, names):
    if existing.strip():
        tomllib.loads(existing)
    # 테이블 경계에서만 분리하여 다른 설정과 주석을 유지합니다.
    blocks = re.split(r"(?m)(?=^[ \t]*\[)", existing)
    kept = []
    prefix = skills_root.as_posix().rstrip("/") + "/"
    for block in blocks:
        if re.match(r"\s*\[\[skills\.config\]\]", block):
            parsed = tomllib.loads(block)
            path = parsed.get("skills", {}).get("config", [{}])[0].get("path", "")
            normalized = path.replace("\\", "/")
            if normalized.casefold().startswith(prefix.casefold()):
                continue
        kept.append(block)
    text = "".join(kept).rstrip() + "\n"
    for name in names:
        path = (skills_root / name / "SKILL.md").as_posix()
        text += '\n[[skills.config]]\npath = ' + json.dumps(path, ensure_ascii=False) + '\nenabled = true\n'
    tomllib.loads(text)
    return text


def install(source, target):
    source = safe_path(source)
    target = safe_path(target)
    if not source.is_dir():
        raise ValueError(f"스킬 원본 디렉터리 없음: {source}")
    if target == source or target.is_relative_to(source) or source.is_relative_to(target):
        raise ValueError("원본과 대상 디렉터리가 겹칩니다")
    codex = safe_path(target / ".codex")
    skills_root = safe_path(codex / "skills")
    files = list(tree_files(source))
    sheets = []
    for path in files:
        if path.suffix != ".md" or any(x in {"references", "scripts", "assets"} for x in path.relative_to(source).parts[:-1]):
            continue
        text = path.read_text(encoding="utf-8-sig")
        front = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.S)
        if front and re.search(r"(?m)^name:\s*\S", front[1]) and re.search(r"(?m)^description:\s*\S", front[1]):
            relative = path.relative_to(source)
            stem = relative.parent if path.name == "SKILL.md" else relative.with_suffix("")
            name = checked_name(re.sub(r"[\\/\s]+", "_", str(stem)).strip("_."))
            sheets.append((name, path))
    if not sheets:
        raise ValueError("스킬 시트가 없습니다")
    names = [name for name, _ in sheets]
    if len(set(names)) != len(names):
        raise ValueError("중복된 배포 디렉터리 이름")
    plan = {}

    def add(src, dest):
        safe_path(dest)
        if not dest.is_relative_to(skills_root):
            raise ValueError(f"배포 범위 밖 경로: {dest}")
        if dest in plan and plan[dest] != src:
            raise ValueError(f"배포 경로 충돌: {dest}")
        plan[dest] = src

    package_roots = []
    for name, path in sheets:
        if path.name == "SKILL.md":
            package_roots.append(path.parent)
            for resource in files:
                if resource.is_relative_to(path.parent):
                    add(resource, skills_root / name / resource.relative_to(path.parent))
        else:
            add(path, skills_root / name / "SKILL.md")
    # 어휘 레지스트리처럼 SKILL.md가 없는 최상위 공유 폴더도 유지합니다.
    for path in files:
        rel = path.relative_to(source)
        if len(rel.parts) > 1 and not any(path.is_relative_to(package) for package in package_roots):
            if not any(sheet.is_relative_to(source / rel.parts[0]) for _, sheet in sheets):
                checked_name(rel.parts[0])
                add(path, skills_root / rel)
    managed = {dest.relative_to(skills_root).parts[0] for dest in plan}
    previous = read_managed(codex)
    stale = []
    for name in sorted(previous - managed):
        path = safe_path(skills_root / checked_name(name))
        if path.exists():
            if not path.is_dir():
                raise ValueError(f"삭제 대상이 디렉터리가 아님: {path}")
            list(tree_files(path))
            stale.append(path)
    config = safe_path(codex / "config.toml")
    existing = config.read_text(encoding="utf-8-sig") if config.exists() else ""
    new_config = config_text(existing, skills_root, sorted(names))
    # 모든 경로·매니페스트·설정 검사를 쓰기 전에 완료합니다.
    for dest, src in plan.items():
        if dest.exists() and not dest.is_file():
            raise ValueError(f"파일 대상 충돌: {dest}")
        if src.suffix.lower() in {".md", ".json", ".py", ".ps1", ".sh", ".txt", ".html"}:
            src.read_bytes().decode("utf-8", errors="strict")
    for dest, src in plan.items():
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        if hashlib.sha256(dest.read_bytes()).digest() != hashlib.sha256(src.read_bytes()).digest():
            raise ValueError(f"복사 후 무결성 실패: {dest}")
    config.write_text(new_config, encoding="utf-8", newline="\n")
    if config.read_text(encoding="utf-8") != new_config:
        raise ValueError("설정 UTF-8 재검증 실패")
    for path in stale:
        # 단일 경로 이름과 실제 조상을 다시 확인한 관리 폴더만 삭제합니다.
        safe_path(path)
        if path.parent != skills_root:
            raise ValueError(f"삭제 범위 이탈: {path}")
        shutil.rmtree(path)
    manifest = codex / "install-codex-skills.manifest.json"
    data = json.dumps({"skillNames": sorted(names), "managedNames": sorted(managed)}, ensure_ascii=False, indent=2) + "\n"
    manifest.write_text(data, encoding="utf-8", newline="\n")
    if manifest.read_text(encoding="utf-8") != data:
        raise ValueError("매니페스트 UTF-8 재검증 실패")
    legacy = codex / "install-codex-skills.manifest.txt"
    if legacy.exists():
        legacy.write_text("".join(name + "\n" for name in sorted(managed)), encoding="utf-8", newline="\n")
    print(f"PASS: 스킬 {len(names)}개, 복사 파일 {len(plan)}개, 제거된 관리 폴더 {len(stale)}개")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", required=True)
    parser.add_argument("--target-dir", required=True)
    parser.add_argument("--skill-source-dir", default="codex-skills")
    args = parser.parse_args()
    source = Path(args.skill_source_dir)
    if not source.is_absolute():
        source = Path(args.source_root) / source
    try:
        install(source, Path(args.target_dir))
    except (OSError, ValueError, KeyError) as error:
        print(f"FAIL: {error}; 부분 복사 가능성이 있으면 원인을 복구한 뒤 같은 대상으로 재실행하세요.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
