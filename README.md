# nowonbun-harness

Codex 기반 로컬 AI 작업 환경에서 사용하는 하네스 문서, 스킬 문서, 런타임 규칙, 보조 스크립트를 관리하는 저장소다.

현재 이 저장소의 중심은 애플리케이션 소스 코드 보관이 아니라, **에이전트 실행 규칙과 작업 자산 관리**다.

## 개요

이 저장소에는 다음 성격의 파일이 함께 있다.

- 전역 규칙 문서: `global_instructions.md`
- 워크스페이스 규칙 문서: `AGENTS.md`
- 사용자 직접 실행용 Claude 검토 프로필: `CLAUDE.md`
- Codex 스킬 문서 모음: `codex-skills/`
- 사용자 직접 Claude 실행용 스킬 문서 모음: `claude-skills/`
- 참고 문서: `doc/`
- 배포 스크립트: `script/`
- 변경 이력/보조 보관본: `backup_skills/`

즉, 이 저장소는 “프로젝트 설명서”라기보다 **AI 에이전트 운영 체계와 스킬 자산을 관리하는 하네스 저장소**에 가깝다.

## 핵심 문서

### `global_instructions.md`
- 시스템 정체성
- 전역 원칙
- 안전 경계
- 우선순위 모델

### `AGENTS.md`
- 워크스페이스 범위와 폴더 책임
- 실행 트리거
- 워크플로
- 중지 조건과 보고 형식

### `CLAUDE.md`
- 사용자가 Claude 또는 Claude Code를 직접 실행할 때 적용하는 수동 검토 기준
- 헌법 계층이나 Codex 런타임 규칙이 아니며 자동 교차 검토를 시작하지 않음

## 디렉터리 구조

```text
nowonbun-harness/
├─ global_instructions.md
├─ AGENTS.md
├─ CLAUDE.md
├─ README.md
├─ codex-skills/
│  ├─ action-management_ai-agent/
│  │  └─ SKILL.md
│  ├─ action-management_automation/
│  │  └─ SKILL.md
│  ├─ action-management_reality-check/
│  │  └─ SKILL.md
│  ├─ runtime-management_work-runtime/
│  │  └─ SKILL.md
│  ├─ tool-usage-management_github-cli/
│  │  └─ SKILL.md
│  ├─ vocabulary-management/
│  │  └─ vocabulary-registry.md
│  ├─ vocabulary-management_vocabulary-rule/
│  │  └─ SKILL.md
│  └─ ...
├─ doc/
├─ script/
├─ history/
├─ backup_skills/
└─ claude-skills/
```

## `codex-skills` 구성

`codex-skills/` 아래 스킬은 폴더 단위로 관리하고, 각 폴더의 본문 문서는 `SKILL.md`다.
기존 관리 규칙은 주로 `분류명_스킬명/`, 독립적인 작업 스킬은 고유 이름의 폴더를 사용한다.

예:
- `action-management_ai-agent/SKILL.md`
- `action-management_automation/SKILL.md`
- `action-management_reality-check/SKILL.md`
- `runtime-management_work-runtime/SKILL.md`
- `tool-usage-management_github-cli/SKILL.md`
- `vocabulary-management_vocabulary-rule/SKILL.md`

별도로 `vocabulary-management/` 폴더에는 활성 어휘 레지스트리인 `vocabulary-registry.md`가 있다.

분류 기준은 대략 다음과 같다.

- `action-management_*`: 작업 수행 방식
- `runtime-management_*`: 실행 중 공통 제어 규칙
- `skill-management_*`: 스킬/거버넌스 규칙
- `tool-usage-management_*`: 외부 도구/MCP 사용 규칙
- `vocabulary-management_*`: 용어 정의와 해석 기준
- `stock-management_*`: 주식 분석 관련 문서

### 작업별 스킬

| 스킬 | 역할 |
| --- | --- |
| [typescript-engineering](codex-skills/typescript-engineering/SKILL.md) | 프런트·배치 공통 TypeScript 계약·비동기 경계 |
| [vue-frontend](codex-skills/vue-frontend/SKILL.md) | Vue 버전·반응성·화면·상태·사용자 행동 검증 |
| [java-service](codex-skills/java-service/SKILL.md) | Java 서비스·권한·업무 트랜잭션 |
| [java-persistence](codex-skills/java-persistence/SKILL.md) | JPA 우선 영속성 설계·Hibernate 조회·조건부 MyBatis 매핑 |
| [internal-batch](codex-skills/internal-batch/SKILL.md) | Python·TypeScript 배치의 중복·재시도·재개·부분 실패 |
| [software-design](codex-skills/software-design/SKILL.md) | 설계 대안·공개 계약·의존성 경계 |
| [skill-behavior-check](codex-skills/skill-behavior-check/SKILL.md) | 합성 시나리오와 관찰 증거의 행동 계약 평가 |
| [project-skill-design](codex-skills/project-skill-design/SKILL.md) | 공통 제약을 보존하는 프로젝트 전용 스킬 작성 |
| [subagent-orchestration](codex-skills/subagent-orchestration/SKILL.md) | 명시적으로 허용된 서브에이전트 배정·파일 소유권·회수·통합 검증 |
| [skill-search-ecc](codex-skills/skill-search-ecc/SKILL.md) | 튜닝 시 로컬 ECC 색인·gh 변경 확인·보안 검토 |

프로젝트 파일과 실제 의존성에 맞는 스킬만 선택한다.
이 목록은 Spring Boot·JPA·MyBatis·Pinia·Nuxt 사용이나 특정 버전을 가정하지 않는다.
스킬의 출처 링크는 참고 근거이며 일반 개발 실행에서 원격 검색·설치를 요구하지 않는다.

## 스크립트

`script/`에는 Codex 스킬 배포용 스크립트가 있다.

- `install-codex-skills.ps1`: Windows PowerShell용
- `install-codex-skills.sh`: macOS/Linux용

두 진입점은 Python 3.11 이상과 `script/install_codex_skills.py`를 사용한다. 스킬 본문뿐 아니라 패키지의 references·scripts·assets 및 공유 어휘 자료를 함께 복사하고 기존 비관리 설정을 보존한다. Python이 없으면 복사 전에 종료한다. Bash에서는 `PYTHON` 환경 변수로 실행기를 지정할 수 있다.

## 작업 시 참고

이 저장소를 수정할 때는 보통 아래 문서를 먼저 확인하면 된다.

1. `global_instructions.md`
2. `AGENTS.md`
3. 해당 작업과 직접 관련된 `codex-skills/...` 문서
4. 사용자가 Claude를 직접 실행하여 검토할 때만 `CLAUDE.md`

## 저장소 성격 요약

- 목적: 로컬 AI 작업 하네스 운영
- 중심 자산: 규칙 문서, 스킬 문서, 런타임 제어 문서, 배포 스크립트
- 주 사용 시나리오:
  - Codex 작업 규칙 관리
  - 스킬 문서 작성 및 배포
  - MCP 사용 규칙 정리
  - 로컬 검증 절차 유지

## 외부 AI 사용 원칙

- Codex가 MCP나 CLI를 통해 다른 AI를 자동 호출하는 검토 체계는 사용하지 않는다.
- 별도 AI 검토가 필요하면 사용자가 `CLAUDE.md`를 수동 검토 프로필로 사용해 직접 실행하고 필요한 결과만 현재 작업에 제공한다.
- Codex 작업의 기본 완료 기준은 저장소 파일, 실행 로그 및 로컬 검증 결과다.

## 비고

기존 README에 있던 개인 언어별 소스 저장소 설명은 현재 루트 구조와 맞지 않아 제거했다.  
현재 루트 기준으로는 하네스 운영 문서와 스킬 체계가 저장소의 주된 성격이다.
