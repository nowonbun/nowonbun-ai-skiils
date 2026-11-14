# github-cli 스킬 설명

## 목적
- GitHub 원격 작업을 `gh` CLI로 처리하고 로컬 `git` 작업과 구분한다.

## 핵심 규칙
- `gh` 설치·인증과 호스트·저장소·리소스 대상을 확인한다.
- 전용 명령을 우선 사용하고 미지원 작업은 `gh api`로 처리한다.
- API의 HTTP 메서드를 명시하고 현재 상태가 필요한 쓰기는 먼저 조회한다.
- 실패한 쓰기는 반영 여부를 확인한 후 재실행하여 중복 생성을 막는다.
- 워크스페이스 트리거는 `AGENTS.md`, 위임된 공유 제어는 `work-runtime`이 소유한다.

## 실행 규칙
- [github-cli SKILL.md](../../../codex-skills/tool-usage-management_github-cli/SKILL.md)를 참조한다.
