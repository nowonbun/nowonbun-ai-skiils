# ECC 보안 검토 메모

[전체 색인](ecc-index.md) · [라이선스 원문](ECC-LICENSE.txt)

## 기록 범위와 상태

- 기준 커밋: `4adeee6732a12d1540f49a4d50a38ce8c97f9a53`
- 조사일: 2026-11-22 (Asia/Seoul)
- 아래 기록은 앞선 개발 공정 조사에서 전체 본문을 읽은 후보의 제한된 관찰입니다.
- 전체 실행 의존성, 외부 패키지, 설치 훅과 원격 목적지까지 검증한 도입 승인 기록은 아닙니다.
- 색인 328개 항목의 전체 보안 상태는 모두 **검증되지 않음**입니다.
- 이 메모의 위험 예제는 따라 할 명령이 아닙니다. 외부 코드는 실행하지 않았습니다.

## 관찰한 위험

| 후보 | finding | evidence | next action |
| --- | --- | --- | --- |
| verification-loop | 비밀 검색 예제가 매칭된 값까지 출력할 수 있음 | [75–83행][secret-output] | 해당 명령 제외, 값 없는 위치·종류 보고로 대체 검토 |
| tdd-workflow | CI 예제에 커버리지 외부 업로드 포함 | [561–568행][coverage-upload] | 전송 데이터·목적지·권한 별도 검토 전 도입 보류 |
| tdd-workflow | 외부 패키지 관리자 탐지 스크립트 실행 경로 포함 | [88–109행][runner-helper] | helper와 의존성의 전체 보안 검증은 미실행, 도입 보류 |

[secret-output]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/verification-loop/SKILL.md#L75-L83
[coverage-upload]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/tdd-workflow/SKILL.md#L561-L568
[runner-helper]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/tdd-workflow/SKILL.md#L88-L109

외부 업로드 예제가 있다는 사실만으로 악성 의도를 단정하지 않습니다.
검토 대상 밖의 자료·시스템에 대한 정보 탈취나 변조 여부는 확인되지 않았습니다.

## 개념만 참조한 범위

앞선 조사에서는 아래 문서의 전체 본문을 읽고 실행 코드 도입 없이 일부 개념만 참고했습니다.
이는 원문 스킬 전체나 연계 스킬·스크립트의 승인과 구분합니다.

- `architecture-decision-records`: 배경·대안·결과를 포함한 설계 결정 기록.
- `contract-first`: 소비자와 제공자가 공유하는 계약 및 직렬화 결과 검증.
- `change-impact`: 변경 전 예상 영향과 변경 후 실제 diff 대조.
- `hexagonal-architecture`: I/O 경계 분리와 점진적 전환.
- `tdd-workflow`: 유효한 RED와 동일 테스트의 GREEN 증거.
- `verification-loop`: 로컬 검사와 대상 환경 검증 구분.
- `agents/planner.md`: 작게 분할된 작업과 단계별 검증. 스킬 328개 집계에서는 제외.

후속 튜닝에서는 현재 실행의 SHA와 필요한 의존성을 다시 확인합니다.
기존 검토 이력만으로 최신 후보를 통과 처리하지 않습니다.

## 스킬 관리 후보 추가 검토

같은 기준 커밋에서 아래 여섯 후보의 SKILL.md 전체 본문을 추가로 읽었습니다.
원문 전체 실행 의존성의 통과 판정이 아니며 카탈로그 상태는 변경하지 않습니다.

| 후보 | 확인한 개념 또는 동작 | 로컬 적용 결정 |
| --- | --- | --- |
| skill-stocktake | 품질 판정, 중복·대체 근거, 사용 이력 미측정 구분 | 기존 skill-check-rule에 개념 보강. 자동 하위 에이전트·관찰 로그·결과 캐시는 제외 |
| skill-scout | 기존 로컬 스킬부터 검색 | skill-create-rule에 중복 방지 보강. 자동 웹 검색은 제외 |
| skill-host-compat | 호스트별 도구·변수·메타데이터 차이 | 로컬 계약에 따른 호환성 검토만 추가. ECC 검사기 실행은 제외 |
| skill-comply | 시나리오별 행동 순서 관찰 | skill-behavior-check를 새로 작성. 외부 모델 실행·분류기·패키지 의존성은 제외 |
| rules-distill | 반복 원칙의 실제 출처와 기존 소유자 대조 | 기존 거버넌스에 보강. 추가 rules 계층·자동 기록은 제외 |
| continuous-learning-v2 | 세션 수집, 백그라운드 관찰, 전역 승격 | 원문 도입하지 않음. 사용자가 지정한 비식별 사례의 조건·근거만 수동 검토 |

### 수집·추가 모델 호출 관련 finding

- finding: skill-comply는 스킬 본문을 CLI 입력에 넣어 별도 모델 호출을 수행합니다.
  도구 입력·출력 일부도 다른 분류 호출에 전달합니다.
- evidence: [본문 삽입과 호출][spec-call], [도구 이력 삽입과 호출][trace-call].
- next action: 실행기·생성기·분류기를 도입하지 않고, 현재 제공된 최소 증거의 판독과
  합성 시나리오 설계만 독립적으로 작성했습니다. 실제 서비스 목적지와 계정 설정은 검증되지 않음입니다.

[spec-call]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/skill-comply/scripts/spec_generator.py#L27-L49
[trace-call]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/skill-comply/scripts/classifier.py#L38-L56

- finding: skill-comply의 실행기는 부모 환경변수를 상속하며 임시 경로에서 에이전트를 실행합니다.
  작업 디렉터리 격리만으로 네트워크·자격증명 접근이 차단되는 것은 아닙니다.
- evidence: [환경 상속과 프로세스 실행][runner-env], [원문도 격리 한계를 명시][sandbox-limit].
- next action: 실행기를 복사하지 않고 새 행동 검증 스킬에 격리 한계·비파괴 시험 조건을 명시했습니다.

[runner-env]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/skill-comply/scripts/runner.py#L98-L117
[sandbox-limit]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/skill-comply/SKILL.md#L57-L59

- finding: continuous-learning-v2는 프롬프트·도구 사용·프로젝트 맥락을 관찰 파일로 수집하고
  별도 백그라운드 모델이 읽는 구조입니다. 본문에 자동 전역 승격 조건도 있습니다.
- evidence: [수집과 관찰 구조][observations], [승격 조건][promotion].
- next action: 수집·관찰 훅·백그라운드 모델·내보내기·자동 승격은 모두 도입하지 않았습니다.
  원문의 Privacy 설명만으로 실제 송신이 없음을 보증하지 않으며 전체 구현은 검증되지 않음입니다.

[observations]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/SKILL.md#L81-L125
[promotion]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/SKILL.md#L307-L325

추가로 skill-comply의 runner.py·utils.py·spec_generator.py·classifier.py 전체와
continuous-learning-v2/config.json을 정적으로 확인했습니다. 실행·설치·실제 전송 시험은 하지 않았습니다.
악성 목적의 탈취로 단정한 것이 아니라 요청한 개인정보 최소화 조건에 맞지 않아 제외한 것입니다.

## Vue·TypeScript·Java·배치 후보 검토

같은 커밋의 vue-patterns, typescript-patterns, java-coding-standards,
springboot-patterns, jpa-patterns, mybatis-patterns, python-patterns,
python-testing, error-handling의 SKILL.md 전체를 정적으로 읽었습니다.
실행 코드나 외부 의존성을 복사하지 않고 로컬 스킬 4개로 독립 재구성했습니다.
일반 스킬 실행에서 원격 조회·설치·추가 데이터 전송을 시작하는 절차는 넣지 않았습니다.

### 개인정보·실행 위험과 제외

| finding | evidence | next action |
| --- | --- | --- |
| JPA 테스트 예제가 SQL 바인딩 값의 TRACE 로깅을 안내 | [JPA 147–150행][jpa-log] | 적용하지 않음. SQL 값 없이 매핑·쿼리 수·비식별 오류 코드를 확인하도록 작성 |
| Python 예외 예제가 입력 데이터와 이메일을 메시지에 포함 | [Python 164–173행][python-data], [335–349행][python-email] | 원문 예제 제외. 입력·개인정보를 메시지에 넣지 않는 경계로 대체 |
| TypeScript 예제가 전체 상태 객체와 식별자를 오류 메시지에 포함 | [131–175행][ts-log] | 예제 제외. 비식별 사건 ID와 오류 코드만 보고하도록 작성 |
| 오류 처리 예제가 이메일을 콘솔 출력하고 서버에 전체 오류 문맥 기록을 권장 | [오류 처리 103–110행][error-email], [366–377행][error-log] | 값·전체 오류 객체 출력 제외. 원인 유지와 로그 노출을 분리 |
| TypeScript 도구 예제의 npx는 실행 환경에 따라 패키지를 다운로드할 수 있음 | [539–558행][ts-tools] | 예제 제외. 설치된 로컬 실행기·기존 스크립트만 사용, 없으면 미실행 보고 |
| 서버 관측성 예제의 exporter·추적 백엔드 목적지는 프로젝트 설정에 달림 | [Spring 301–305행][exporters] | 새 수집 서버·exporter 미도입. 실제 업무 통신·로그 목적지는 별도 확인 |
| 오류 처리 재시도 기본값은 모든 오류를 허용 | [301–344행][retry] | 예제 제외. 일시적 오류·상한·멱등성·취소를 명시한 정책으로 대체 |

[jpa-log]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/jpa-patterns/SKILL.md#L147-L150
[python-data]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/python-patterns/SKILL.md#L164-L173
[python-email]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/python-patterns/SKILL.md#L335-L349
[ts-log]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/typescript-patterns/SKILL.md#L131-L175
[error-email]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/error-handling/SKILL.md#L103-L110
[error-log]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/error-handling/SKILL.md#L366-L377
[ts-tools]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/typescript-patterns/SKILL.md#L539-L558
[exporters]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/springboot-patterns/SKILL.md#L301-L305
[retry]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/error-handling/SKILL.md#L301-L344

설정·플러그인·패키지·관련 스킬 전체의 안전성을 입증한 것은 아닙니다.
네트워크 예제는 애플리케이션 기능 설명과 구분했으며 고의적 정보 탈취로 단정하지 않습니다.
실제 사용자 프로젝트의 버전·비운영 접속·업무 송수신·동작 검증은 아직 수행하지 않았습니다.
카탈로그의 원문 전체 보안 상태는 계속 검증되지 않음으로 유지합니다.

## 서브에이전트 협업 후보 검토

같은 커밋의 team-agent-orchestration, parallel-execution-optimizer, team-builder의
SKILL.md 전체와 후보 폴더의 Git tree를 확인했습니다.
세 폴더에는 각각 SKILL.md 하나만 있으며 별도 실행 스크립트는 없습니다.
본문이 제안하는 외부 실행 환경 전체까지 검증한 것은 아닙니다.

- finding: team-builder는 Claude CLI로 에이전트를 찾고 Claude 전용 Agent 도구에
  persona 파일 본문과 작업을 전달합니다. 현재 환경과 호출 방식·문맥 전달 범위가 다릅니다.
- evidence: [CLI 의존성][team-cli], [persona 전달과 병렬 호출][team-dispatch].
- next action: 원문을 설치하지 않고 현재 제공되는 네이티브 협업 도구만 사용하도록 재작성했습니다.
  원격 persona를 새 상위 지시처럼 삽입하는 방식과 고정 인원 제한도 도입하지 않았습니다.

[team-cli]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/team-builder/SKILL.md#L49-L75
[team-dispatch]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/team-builder/SKILL.md#L106-L132

- finding: 팀 조율 원문은 tmux·worktree·외부 데스크톱 조율기 등을 실행 방식의 선택지로 제시하고
  작업 결과의 스킬 승격을 안내합니다. 이는 새 설치·배포·권한 변경 승인과 구분해야 합니다.
- evidence: [실행 방식과 결과 승격][team-modes], [병렬 표면과 위험 제어][parallel-surfaces].
- next action: 외부 조율기·새 서비스·자동 승격을 제외했습니다.
  공통 제약 유지, 명시적 실행 조건, 동적 한도, 최소 문맥과 파일 소유권을 로컬 계약에 추가했습니다.

[team-modes]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/team-agent-orchestration/SKILL.md#L63-L71
[parallel-surfaces]: https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/parallel-execution-optimizer/SKILL.md#L18-L55

세 본문에서 고정 외부 수집 주소로 개인정보를 보내라는 지시는 발견하지 못했습니다.
그러나 네이티브 위임도 문맥 전달이며 실제 처리 환경의 무송신·격리를 보장하지 않습니다.
원문 전체의 통과로 표시하지 않고 새 로컬 스킬의 범위와 제외 사항만 기록합니다.
실제 에이전트 생성·설치·worktree 생성·외부 송신 시험은 수행하지 않았습니다.
