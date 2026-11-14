"""네트워크 없이 오프라인 규약 패키지의 정적 무결성을 검사합니다."""

import hashlib
import json
import re
from pathlib import Path


def safe_path(root, relative):
    path = (root / relative).resolve(strict=True)
    if not path.is_relative_to(root):
        raise ValueError(f"범위 밖 참조: {relative}")
    return path


def check_file(root, entry):
    path = safe_path(root, entry["path"])
    data = path.read_bytes()
    if len(data) != entry["bytes"]:
        raise ValueError(f"파일 크기 불일치: {entry['path']}")
    if hashlib.sha256(data).hexdigest() != entry["sha256"]:
        raise ValueError(f"파일 해시 불일치: {entry['path']}")
    text = data.decode("utf-8", errors="strict")
    if not text.strip() or "\ufffd" in text:
        raise ValueError(f"빈 본문 또는 문자 손상: {entry['path']}")


def validate(root):
    root = root.resolve(strict=True)
    skill = safe_path(root, "SKILL.md").read_text(encoding="utf-8")
    manifest = json.loads(
        safe_path(root, "references/snapshot.json").read_text(encoding="utf-8")
    )
    entries = manifest["files"]
    paths = {entry["path"] for entry in entries}
    if len(paths) != len(entries):
        raise ValueError("중복 스냅샷 경로")
    for entry in entries:
        check_file(root, entry)
    for normalization in manifest.get("link_normalizations", []):
        path = safe_path(root, normalization["path"])
        restored = path.read_bytes().decode("utf-8")
        for rewrite in normalization["rewrites"]:
            current = "](" + rewrite["to"] + ")"
            if current not in restored:
                raise ValueError(f"정규화된 링크 누락: {path}")
            restored = restored.replace(current, "](" + rewrite["from"] + ")", 1)
        if hashlib.sha256(restored.encode("utf-8")).hexdigest() != normalization["original_sha256"]:
            raise ValueError(f"링크 외 원문 변경: {path}")
    for target in re.findall(r"\]\(([^)]+)\)", skill):
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target):
            raise ValueError(f"스킬 진입점의 온라인 참조: {target}")
        path = target.split("#", 1)[0]
        if path:
            safe_path(root, path)
    for conversion in manifest["html_conversions"]:
        if not conversion["all_text_nodes_preserved"]:
            raise ValueError(f"변환 누락: {conversion['reference']}")
        if conversion["source"] not in paths or conversion["reference"] not in paths:
            raise ValueError("등록되지 않은 변환 파일")
    for heading in ["Must", "Must NOT", "Definition of Done"]:
        if f"# {heading}\n" not in skill:
            raise ValueError(f"필수 섹션 누락: {heading}")
    return len(entries), len(manifest["html_conversions"])


if __name__ == "__main__":
    try:
        files, conversions = validate(Path(__file__).resolve().parents[1])
    except (OSError, ValueError, KeyError) as error:
        raise SystemExit(f"FAIL: {error}") from error
    print(f"PASS: {files}개 스냅샷 파일, {conversions}개 전체 본문 변환, 로컬 참조")
