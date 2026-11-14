"""격리된 임시 대상에서 두 배포 진입점의 리소스·재실행·경계 계약을 검사합니다."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import unittest
import uuid


ROOT = Path(__file__).resolve().parents[2]
SCRATCH = Path(os.environ["SKILL_TEST_SCRATCH"]).resolve(strict=True)


class SkillInstallationTest(unittest.TestCase):
    def setUp(self):
        self.temp = SCRATCH / ("skill-install-" + uuid.uuid4().hex)
        self.temp.mkdir()
        self.source = self.temp / "source"
        self.target = self.temp / "target"
        package = self.source / "codex-skills" / "sample"
        (package / "references").mkdir(parents=True)
        (package / "scripts").mkdir()
        (package / "SKILL.md").write_text(
            "---\nname: sample\ndescription: 검증용 스킬\n---\n"
            "# Sample\n# Must\n# Must NOT\n# Definition of Done\n",
            encoding="utf-8",
        )
        (package / "references" / "guide.md").write_text("한글 규약\n", encoding="utf-8")
        (package / "scripts" / "check.py").write_text("print('ok')\n", encoding="utf-8")
        shared = package.parent / "vocabulary-management"
        shared.mkdir()
        (shared / "vocabulary-registry.md").write_text("용어 정의\n", encoding="utf-8")

    def tearDown(self):
        resolved = self.temp.resolve(strict=True)
        assert resolved != SCRATCH and resolved.is_relative_to(SCRATCH)
        shutil.rmtree(resolved)

    def install(self, shell):
        env = dict(os.environ, SOURCE_ROOT=self.source.as_posix(), TARGET_DIR=self.target.as_posix(), PYTHON=sys.executable)
        env.pop("SKILL_SOURCE_DIR", None)
        if shell == "powershell":
            command = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                       str(ROOT / "script/install-codex-skills.ps1"),
                       "-SourceRoot", str(self.source), "-TargetDir", str(self.target)]
        else:
            bash = Path("C:/Program Files/Git/bin/bash.exe") if os.name == "nt" else Path(shutil.which("bash") or "")
            if not bash.is_file():
                self.skipTest("Bash 실행기를 찾을 수 없음")
            command = [str(bash), str(ROOT / "script/install-codex-skills.sh")]
        return subprocess.run(command, env=env, capture_output=True, timeout=60)

    def exercise_resources(self, shell):
        result = self.install(shell)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        skills = self.target / ".codex/skills"
        self.assertEqual((skills / "sample/references/guide.md").read_text(encoding="utf-8"), "한글 규약\n")
        self.assertTrue((skills / "sample/scripts/check.py").is_file())
        self.assertTrue((skills / "vocabulary-management/vocabulary-registry.md").is_file())
        unrelated = skills / "user-owned"
        unrelated.mkdir()
        (unrelated / "keep.txt").write_text("keep", encoding="utf-8")
        config = self.target / ".codex/config.toml"
        config.write_text(config.read_text(encoding="utf-8") + '\n[other]\nvalue = "한글"\n', encoding="utf-8")
        result = self.install(shell)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue((unrelated / "keep.txt").is_file())
        text = config.read_text(encoding="utf-8")
        self.assertEqual(text.count('[[skills.config]]'), 1)
        self.assertIn('[other]\nvalue = "한글"', text)

    def test_powershell_resources_and_rerun(self):
        self.exercise_resources("powershell")

    def test_bash_resources_and_rerun(self):
        self.exercise_resources("bash")

    def exercise_manifest_guard(self, shell):
        codex = self.target / ".codex"
        codex.mkdir(parents=True)
        (codex / "outside").mkdir()
        sentinel = codex / "outside/keep.txt"
        sentinel.write_text("keep", encoding="utf-8")
        (codex / "install-codex-skills.manifest.json").write_text(
            json.dumps({"skillNames": ["../outside"]}), encoding="utf-8")
        (codex / "install-codex-skills.manifest.txt").write_text("../outside\n", encoding="utf-8")
        result = self.install(shell)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("관리 대상".encode("utf-8"), result.stderr)
        self.assertTrue(sentinel.is_file())

    def test_powershell_rejects_manifest_escape(self):
        self.exercise_manifest_guard("powershell")

    def test_bash_rejects_manifest_escape(self):
        self.exercise_manifest_guard("bash")

    def test_powershell_removes_only_stale_managed_package(self):
        self.assertEqual(self.install("powershell").returncode, 0)
        skills = self.target / ".codex/skills"
        stale = skills / "sample"
        (self.source / "codex-skills/sample/SKILL.md").rename(
            self.source / "codex-skills/sample/NOT_A_SKILL.txt")
        replacement = self.source / "codex-skills/replacement"
        replacement.mkdir()
        (replacement / "SKILL.md").write_text(
            "---\nname: replacement\ndescription: 대체 스킬\n---\n", encoding="utf-8")
        self.assertEqual(self.install("powershell").returncode, 0)
        # SKILL.md 없는 폴더는 공유 자료로 남으므로 원본에서 패키지를 제거합니다.
        package = self.source / "codex-skills/sample"
        assert package.resolve().is_relative_to(self.temp.resolve())
        shutil.rmtree(package)
        self.assertEqual(self.install("powershell").returncode, 0)
        self.assertFalse(stale.exists())
        self.assertTrue((skills / "replacement/SKILL.md").is_file())

    def test_powershell_rejects_invalid_utf8_config_before_copy(self):
        codex = self.target / ".codex"
        codex.mkdir(parents=True)
        config = codex / "config.toml"
        config.write_bytes(b"\xff\xfe\x80")
        result = self.install("powershell")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(config.read_bytes(), b"\xff\xfe\x80")
        self.assertFalse((codex / "skills/sample/SKILL.md").exists())

    def test_repository_packages_install_and_validate(self):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(ROOT / "script/install_codex_skills.py"),
             "--source-root", str(ROOT), "--target-dir", str(self.target)],
            capture_output=True, timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        installed = self.target / ".codex/skills"
        expected = list((ROOT / "codex-skills").glob("*/SKILL.md"))
        self.assertEqual(len(list(installed.glob("*/SKILL.md"))), len(expected))
        validator = installed / "skill-management_skill-coding-rule/scripts/validate_offline.py"
        result = subprocess.run([sys.executable, "-X", "utf8", str(validator)], capture_output=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        checker = installed / "skill-management_skill-check-rule/scripts/validate-skills.ps1"
        result = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(checker), "-All"],
            capture_output=True, timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue((installed / "vocabulary-management/vocabulary-registry.md").is_file())


if __name__ == "__main__":
    unittest.main()
