# stock-mcp 검증 명세

## Target
- 스킬 규칙: ../../codex-skills/tool-usage-management_stock-mcp/SKILL.md
- 테스트 식별자: stock-mcp-test.md

## Checks
1. 대상 파일은 UTF-8로 읽을 수 있어야 한다.
2. frontmatter name은 stock-mcp과 일치해야 한다.
3. Must, Must NOT, Definition of Done H1이 존재해야 한다.
4. U+FFFD 대체 문자가 없어야 한다.
5. 상대 SKILL.md 참조가 있으면 실제 파일로 확인되어야 한다.

## Verification Command
~~~powershell
$target = Resolve-Path 'D:/work/nowonbun-ai-skills/codex-skills/tool-usage-management_stock-mcp/SKILL.md'
$test = Resolve-Path 'D:/work/nowonbun-ai-skills/tests/codex/stock-mcp-test.md'
$text = Get-Content -LiteralPath $target -Raw -Encoding UTF8
$text.Length -gt 0 -and $text -match 'name:\s*stock-mcp' -and $text -match '# Must' -and $text -match '# Must NOT' -and $text -match '# Definition of Done' -and -not $text.Contains([char]0xFFFD) -and (Get-Content -LiteralPath $test -Raw -Encoding UTF8).Length -gt 0
~~~

## Expected Evidence
- 대상과 검증 문서는 UTF-8로 읽힌다.
- identity와 필수 구조를 실행 로그로 확인할 수 있다.

## 동작 검증 시나리오
- 일봉과 주봉 요청은 각각 stock_data와 stock_data_week로 구분한다.
- 후보 요청은 recommend_stocks로 처리하고 거래대금 순위를 상승 확률로 보고하지 않는다.
- 후보의 날짜를 생략하면 응답 기준일을 확인하고 최신 거래일이라고 추정하지 않는다.
- 이상·이하 요청과 초과·미만 필터의 경계 차이를 설명한다.
- 현재 스키마에 없는 예측 기능은 지원한다고 가정하지 않는다.
