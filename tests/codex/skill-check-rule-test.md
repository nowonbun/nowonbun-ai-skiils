# skill-check-rule 검증 명세

## Target
- 스킬 규칙: ../../codex-skills/skill-management_skill-check-rule/SKILL.md
- 테스트 식별자: skill-check-rule-test.md

## Checks
1. 대상은 UTF-8로 읽히고 name과 필수 H1이 존재해야 한다.
2. 기본 검사와 명시적 전체 감사가 구분돼야 한다.
3. 수동 검토 프로필은 명시적 요청 없이 수집하거나 완료 조건으로 사용하지 않아야 한다.
4. worktree·백업·이력은 활성 규칙에서 제외돼야 한다.
5. 이 검증은 수동 검토 프로필의 내용을 읽지 않아야 한다.

## Verification Command
~~~powershell
$target = Resolve-Path 'D:/work/nowonbun-ai-skills/codex-skills/skill-management_skill-check-rule/SKILL.md'
$test = Resolve-Path 'D:/work/nowonbun-ai-skills/tests/codex/skill-check-rule-test.md'
$text = Get-Content -LiteralPath $target -Raw -Encoding UTF8
$text.Length -gt 0 -and $text -match 'name:\s*skill-check-rule' -and $text.Contains('기본 검사') -and $text.Contains('전체 감사') -and $text.Contains('명시적으로 검토를 요청받지 않으면 수집하거나 완료 조건에 포함해서는 안 됩니다.') -and $text.Contains('.claude/worktrees') -and $text -match '# Must' -and $text -match '# Must NOT' -and $text -match '# Definition of Done' -and -not $text.Contains([char]0xFFFD) -and (Get-Content -LiteralPath $test -Raw -Encoding UTF8).Length -gt 0
~~~

## Expected Evidence
- 구조·범위·명시적 요청 경계의 정적 검사가 통과한다.
- 이 검사는 외부 검토나 실제 에이전트 실행 동작을 검증하지 않는다.
