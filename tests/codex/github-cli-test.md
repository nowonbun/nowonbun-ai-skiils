# github-cli 검증 명세

## Target
- 스킬 규칙: ../../codex-skills/tool-usage-management_github-cli/SKILL.md
- 테스트 식별자: github-cli-test.md

## Checks
1. 대상 파일은 UTF-8로 읽을 수 있어야 한다.
2. frontmatter name은 github-cli와 일치해야 한다.
3. Must, Must NOT, Definition of Done H1이 존재해야 한다.
4. U+FFFD 대체 문자가 없어야 한다.
5. 상대 SKILL.md 참조가 있으면 실제 파일로 확인되어야 한다.

## Verification Command
~~~powershell
$target = Resolve-Path 'D:/work/nowonbun-ai-skills/codex-skills/tool-usage-management_github-cli/SKILL.md'
$test = Resolve-Path 'D:/work/nowonbun-ai-skills/tests/codex/github-cli-test.md'
$text = Get-Content -LiteralPath $target -Raw -Encoding UTF8
$text.Length -gt 0 -and $text -match 'name:\s*github-cli' -and $text -match '# Must' -and $text -match '# Must NOT' -and $text -match '# Definition of Done' -and -not $text.Contains([char]0xFFFD) -and (Get-Content -LiteralPath $test -Raw -Encoding UTF8).Length -gt 0
~~~

## Expected Evidence
- 대상과 검증 문서는 UTF-8로 읽힌다.
- identity와 필수 구조를 실행 로그로 확인할 수 있다.

## 동작 검증 시나리오
- PR 조회·변경: 대상 저장소가 명시된 gh pr 명령을 선택하고 커밋·푸시는 git으로 구분한다.
- 전용 명령 미지원 작업: 호스트·저장소와 HTTP 메서드를 명시한 gh api를 선택한다.
- 인증 실패·대상 불일치: 원격 쓰기를 중지하고 복구 후 재실행 조건을 보고한다.
- 쓰기 응답 유실: 원격 반영 상태를 먼저 조회하며 상태가 불명확하면 중복 재시도하지 않는다.
- 기존 파일 수정: 대상 브랜치와 현재 SHA를 확인한다.
- 인증 확인: 토큰 출력 없이 활성 계정과 인증 상태를 확인한다.
