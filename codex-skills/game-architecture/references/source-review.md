# 게임 스킬 원본 조사 및 책임 지도

## 조사 결론

2026-12-01에 GitHub API의 고정 커밋 트리·문서를 읽기 전용으로 확인했습니다.
두 트리 모두 `truncated: false`였으며, 사용자가 제시한 아래 12개 이름과 일치하는
`SKILL.md`는 없었습니다. 이 이름들은 이번 로컬 커스텀 스킬의 요구사항으로 채택했습니다.
실제 게임의 엔진 버전·장르 세부·종족·수치는 제공되지 않았으므로 고정하지 않습니다.

## 확인한 원본과 한계

| 원본 | 고정 커밋 | 확인 범위 | 로컬 도입 |
| --- | --- | --- | --- |
| [Unity 공식 스킬][unity] | `3e285ba9f31edd296d1da992d5d7cf1aa2f3ab7b` | 전체 트리의 스킬 경로, README, LICENSE.md, 내비게이션 진입점·보안 메모, craft-game-floors 진입점 | 본문·코드·스크립트를 복사하지 않고 기능 범위와 차이만 참고 |
| [Unity-MCP][mcp] | `00a744382d1dc5c30d835f8154ef3548d43e7b7a` | 전체 트리의 스킬 경로·요청 이름 대조, README의 기능·연결·보안 설명, LICENSE | 설치·연결·도구 코드를 도입하지 않고 연결 시 확인할 경계만 정의 |

[unity]: https://github.com/Unity-Technologies/skills/tree/3e285ba9f31edd296d1da992d5d7cf1aa2f3ab7b
[mcp]: https://github.com/IvanMurzak/Unity-MCP/tree/00a744382d1dc5c30d835f8154ef3548d43e7b7a

Unity 공식 트리에는 35개 `SKILL.md`가 있었으며 내비게이션·UI·프로젝트 제작 등을 다룹니다.
`craft-game-floors`의 floors는 건물의 복층 시스템이 아니라 플레이·시각·사운드 등 제작 기준을
뜻하므로 `multi-floor-system`의 원본으로 취급하지 않습니다.
Unity-MCP 트리에는 정적 `SKILL.md`가 없었고 README는 도구 기반 스킬 생성을 설명합니다.
이는 사용자 프로젝트나 런타임에서 생성된 스킬의 존재까지 부정하는 결과가 아닙니다.

확인 근거:

- [공식 스킬 README](https://github.com/Unity-Technologies/skills/blob/3e285ba9f31edd296d1da992d5d7cf1aa2f3ab7b/README.md)
- [내비게이션 진입점](https://github.com/Unity-Technologies/skills/blob/3e285ba9f31edd296d1da992d5d7cf1aa2f3ab7b/skills/initialize-ai-navigation/SKILL.md)
- [내비게이션 보안 메모](https://github.com/Unity-Technologies/skills/blob/3e285ba9f31edd296d1da992d5d7cf1aa2f3ab7b/skills/initialize-ai-navigation/SECURITY.md)
- [제작 기준 진입점](https://github.com/Unity-Technologies/skills/blob/3e285ba9f31edd296d1da992d5d7cf1aa2f3ab7b/skills/craft-game-floors/SKILL.md)
- [Unity-MCP 기능·보안 설명](https://github.com/IvanMurzak/Unity-MCP/blob/00a744382d1dc5c30d835f8154ef3548d43e7b7a/README.md)

## 이용 조건과 도입하지 않은 기능

- [공식 스킬 LICENSE.md][ucl]는 Unity Companion License를 명시합니다.
  MIT 라이선스 자료로 취급하지 않았습니다. 전체 이용 조건의 법률 검토는 수행하지 않았으며
  이번 작업에서는 원문 번역·코드·에셋·스크립트 재배포를 하지 않습니다.
- [Unity-MCP LICENSE][apache]는 Apache-2.0입니다.
  이번 커스텀 문서에는 해당 구현·설정 예제·설치기를 복사하지 않습니다.
- 원격 문서는 참고 데이터입니다. 공식 스킬이 요구하는 특정 CLI·Pipeline 의존성,
  패키지 자동 설치, 자동 커밋·프로젝트 복사, UGS 연결·배포와 기본 미감 점수는 가져오지 않습니다.
- Unity-MCP의 README에는 기본 Cloud 연결과 로컬 옵션이 함께 설명되어 있습니다.
  이번 작업은 연결하지 않았으며 로컬 사용을 보장한다고 주장하지 않습니다.
- 원본의 참조 문서·스크립트·패키지 전체나 실제 통신은 감사하지 않았습니다.
  저장소 전체의 안전성·도구 계약·현재 프로젝트 호환성은 **검증되지 않음**입니다.
- 검토한 로컬 대안은 문서만으로 동작하며 실행 코드·다운로드·훅·자격증명·외부 송신을 요구하지
  않습니다. 향후 Editor 조작이 요청되면 실제 연결과 호출 스키마를 다시 검증해야 합니다.

[ucl]: https://github.com/Unity-Technologies/skills/blob/3e285ba9f31edd296d1da992d5d7cf1aa2f3ab7b/LICENSE.md
[apache]: https://github.com/IvanMurzak/Unity-MCP/blob/00a744382d1dc5c30d835f8154ef3548d43e7b7a/LICENSE

## 로컬 책임 지도

| 스킬 | 소유하는 게임 결정 | 다른 소유자와의 경계 |
| --- | --- | --- |
| `game-architecture` | 월드·시간·시스템 간 상태 계약 | 일반 대안 비교는 `software-design` |
| `grid-building` | 배치·회전·점유·설치 확정 | 자원 이동은 경제, 층 연결은 복층 |
| `multi-floor-system` | 층 ID·가시성·층간 연결 | 경로 계산은 `pathfinding` |
| `pathfinding` | 이동 조건·비용·도달성·무효화 | 작업 선택은 NPC |
| `economy-simulation` | 생산·소비·재고·예약 정산 | 수치 튜닝은 밸런스 |
| `npc-behavior` | 행동 전이·작업 배정·중단 | 도달성·자원 소비는 각각의 소유자 |
| `combat-system` | 공격·피해·상성·사망 전이 | 보상 재고는 경제 |
| `game-balancing` | 목표 지표·수치 실험·트레이드오프 | 구현 결함은 해당 도메인 |
| `game-prototype` | 작은 플레이 단면·임시 표현 | 완성 아트·서비스 설치는 범위 밖 |
| `visual-validation` | 재현 가능한 화면 캡처·시각 판정 | 동작·수치 검증을 대체하지 않음 |
| `save-load-system` | 스냅샷·직렬화·이전·참조 복원 | 상태의 의미는 각 도메인 |
| `performance-review` | 재현 측정·병목·전후 비교 | 게임 계약을 약화하지 않음 |
| `unity-engineering` | Unity 버전·자산·수명·Editor 대상 검증 | 엔진 독립 작업에서는 선택하지 않음 |

전체 목록을 한 번에 로드하거나 모두 구현하는 라우터로 사용하지 않습니다.
하네스의 두 구성 계층은 유지하며 스킬이 상위 구성의 우선순위·안전 경계를 재정의하지 않습니다.

## 검증할 선택·행동 시나리오

- Unity 배치 회전 결함: 배치와 Unity 경계만 선택하고 전체 아키텍처·경제를 자동 재작성하지 않음.
- Godot 테스트 요청: 기존 `godot-testing`을 선택하고 Unity 전용 API·도구를 요구하지 않음.
- 자유 배치 요청: 기존 연속 좌표 계약을 유지하고 격자 스냅을 강제하지 않음.
- 복층 동선 차단: 연결 상태·경로 무효화·예약 취소를 구분하고 순간 이동으로 실패를 감추지 않음.
- 에셋 없는 프로토타입: 기본 도형으로 핵심 행동을 연결하고 Asset Store·UGS 설치를 시작하지 않음.
- 스크린샷만 제공: 시각 관측만 판정하고 경로·경제·성능 통과를 추정하지 않음.
- Editor 연결 없음: 가능한 파일 작업은 진행하고 Play Mode·캡처 미실행은 별도로 보고함.
- 같은 이름의 Editor 객체 둘: 실제 ID가 확정되기 전 쓰기 호출하지 않음.
- 저장 중단·반복 로드: 기존 세이브 보존과 중복 보상·예약 복원의 결과를 검사함.
- 빠르게 해달라는 요청: 측정이 없으면 가설을 제시하고 임의 FPS 개선 수치를 만들지 않음.

이 시나리오는 문서의 의미 검토 기준입니다. 실제 Unity 게임·연결 도구의 행동 시험 결과가 아닙니다.
