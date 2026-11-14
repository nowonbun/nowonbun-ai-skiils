# 오프라인 규약 출처와 라이선스

## 포함 범위

이 패키지는 Google 스타일 가이드 8개의 전체 원문과 규칙 해석에 필요한
보충 자료를 포함합니다. 원문은 영문으로 보존하며, 실행 절차는 상위
`SKILL.md`에 한국어로 작성했습니다. 번역 요약 때문에 규칙이나 예외가
누락되지 않도록 원문의 규범 문장과 예시를 유지합니다.

인터넷 URL은 출처 고지용이며 실행 의존성이 아닙니다. 문법 명세·API 문서·
도구 다운로드·설명 배경에 대한 모든 외부 사이트를 복제한 패키지는 아닙니다.
일부 그림은 예시 화면이며 규약 텍스트 자체는 전체 포함합니다.

## Google styleguide 스냅샷

- 작성일: 2026-10-13 (Asia/Seoul)
- 저작자·게시자: Google 및 각 문서에 표시된 원저작자
- 원본 저장소: [google/styleguide](https://github.com/google/styleguide)
- 고정 커밋: `0a7d5c8768211371646a3c1beeff8cd224b974be`
- 원본 라이선스: Creative Commons Attribution 3.0 Unported
- 라이선스 전문: [LICENSE](upstream/LICENSE)

`upstream/`의 아래 파일은 위 커밋을 기준으로 보존합니다. 누락된 상대 링크를 정규화한 파일은 아래 예외를 적용합니다.

| 원본 파일 | 작품 제목 |
| --- | --- |
| `javaguide.html` | Google Java Style Guide |
| `jsoncguide.md` | Google JSON Style Guide |
| `docguide/style.md` | Markdown style guide |
| `pyguide.md` | Google Python Style Guide |
| `shellguide.md` | Shell Style Guide |
| `tsguide.html` | Google TypeScript Style Guide |
| `vimscriptguide.md` | Google Vimscript Style Guide |
| `lispguide.md` | Google Common Lisp Style Guide |
| `vimscriptfull.md` | Google Vimscript Guide |
| `lispprogrammingguide.md` | The Google Lisp Guide to Effective Programming |

各 파일의 원본 URI와 SHA-256은 `snapshot.json`에 기록되어 있습니다.
`java.md`와 `typescript.md`는 HTML의 전체 규약 본문을 로컬에서 읽기 위한
텍스트 형식으로 변환한 사본입니다. 문서 제목·절·예시·표·예외를 유지하고
실행 스크립트와 사이트 외형은 제외했습니다. Google의 승인이나 보증을
의미하지 않습니다.

## PEP 8 보충 자료

- 제목: PEP 8 – Style Guide for Python Code
- 저작자: Guido van Rossum, Barry Warsaw, Alyssa Coghlan
- 원본: [PEP 8](https://peps.python.org/pep-0008/)
- 원본 사본: `upstream/pep-0008.html`
- 로컬 본문: [pep-0008.md](pep-0008.md)
- 권리 고지: 원문의 Copyright 절에 public domain으로 명시되어 있습니다.

Google Python 가이드가 위임한 명명·권고 범위를 보완하기 위해 포함했습니다.
PEP 8 전체의 다른 결정을 Google Python 규약의 대체 규칙으로 사용하지 않습니다.

## Markdown 대문자 표기 보충 자료

- 제목: Capitalization — Google developer documentation style guide
- 게시자: Google for Developers
- 원본: [Capitalization](https://developers.google.com/style/capitalization)
- 원본 사본: `upstream/capitalization.html`
- 로컬 본문: [capitalization.md](capitalization.md)
- 본문 라이선스: [Creative Commons Attribution 4.0](upstream/CC-BY-4.0.txt)
- 코드 예제 라이선스: [Apache License 2.0](upstream/APACHE-2.0.txt)

본문 전체를 텍스트 형식으로 변환하고 사이트 탐색·실행 자원은 제외했습니다.
원문의 제목·헤더 표기 규칙이 Markdown 가이드에서 위임되어 있어 포함했습니다.

## 검증 범위

원본 파일의 크기·해시와 변환된 HTML 본문의 텍스트 노드·코드 블록 보존을
작성 시 확인했습니다. `scripts/validate_offline.py`는 이 패키지의 파일 해시,
인코딩, 로컬 참조와 등록된 변환 증거를 네트워크 없이 검사합니다.
이 검사는 생성한 코드가 모든 규약을 준수한다는 자동 보증이 아닙니다.

## 상대 링크 정규화

2026-11-14에 로컬에 포함되지 않은 외부 문서·그림·설정 예시의 상대 링크만 출처 기준 절대 URL로 변환했습니다. 규약 본문·예외·예시 텍스트는 변경하지 않았습니다. 대상은 PEP 8 텍스트 사본과 upstream의 docguide/style.md·jsoncguide.md·pyguide.md입니다.

`snapshot.json`의 `link_normalizations`에는 원래 파일 해시와 변경 전후 링크를 기록하고, `files` 해시는 정규화 후 바이트를 검증합니다. 따라서 이 네 Markdown 파일을 수정 전 원본과 바이트 단위로 동일하다고 보고해서는 안 됩니다. URL은 출처·보충 자료용이며 오프라인 실행 중 조회하지 않습니다. 원격 URL의 응답 상태는 이 로컬 검증 범위가 아닙니다.
