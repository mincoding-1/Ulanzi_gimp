# 편집 보조 액션 5개와 통합 업데이트 — Phase 02 Plan Review

- Mode: `plan_review`
- Subject: `02_plan.md` v1, SHA-256 `048f58cae21624b09988c17d3f91b7c7816e96431986b9f6010a4747067cdc7e`. 이 후보의 첫 독립 검토다.
- Basis: 승인된 `01_conception.md` v1(SHA-256 `16f12f19c9035a1802aa8baefc6fbcd5a8438298d6f00a265f6cde47c589d71d`), 사용자 정식 경로 선택을 기록한 `_pipeline_state.json`(11–16행), 제품 AGENTS 및 `docs/project/Architecture/`의 제품 기준·온톨로지·헌법·아키텍처 가이드, `docs/project/roadmap.md`(13–22행), 활성 Coding OpenCode Profile 및 Manuals 30/60. 정식 경로 선택은 Plan 승인이나 이번 Beta RUN 승인이 아니다.

## 실제 기준과 Plan 평가

- **기준 및 범위:** 선행 `gimp-basic-actions`의 `06_delivery.md`, `06_user_feedback.md`, `05_integration.md`, `05_request.md`를 대조했다. 선행 요청에 식별된 호스트 보존본 `.work/gimp-basic-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.1.0-beta1.zip`은 전달 기록 SHA-256 `094432e797bba9bcb3435e6234716733cb5b550276e35349db8b067df649425b`와 일치했다. 압축을 풀지 않고 ZIP 안을 읽어 단일 설치 루트 `com.ulanzi.ulanzigimp.ulanziPlugin`, 플러그인 UUID `com.ulanzi.ulanzistudio.ulanzigimp`, 중복 없는 액션 UUID 33개 및 전 항목의 D200H/Keypad 제약을 확인했다. ZIP의 카탈로그와 HTML/JS 진입점은 현재 제품 트리의 해당 파일과 바이트가 일치한다. Main이 보존한 GIMP 3.2.2 액션 소스에서 `X`, `D`, `Shift+Q`, `<primary><shift>S`, `<primary><shift>E`를 확인했고, 계획된 5개 요청은 beta1 카탈로그의 기존 요청과 중복되지 않았다. GIMP 키 정의는 Studio의 실제 키 해석을 증명하지 않는다. 단축키만 전달하는 하나의 업데이트 패키지로 묶는 WU는 현재 소스, 사용자 요청 및 제품 경계와 일치한다.
- **U1 — 통합 패키지:** Plan 15행은 최종 소스와 고정 SDK에서 재생성한 파일 경로·내용을 실제 전달 후보와 비교하고, 그 후보를 해시로 식별한 beta1과 별도로 의미 대조한다. 전자는 잘못된 빌드 전달을, 후자는 재현 가능하지만 기존 ID·이름·키·D200H/Keypad 제약을 깨거나 승인 밖 액션을 추가한 빌드를 구별한다. `scripts/build-plugin.py`의 고정 SDK, 설치 식별자, 33개 수 제한 및 매니페스트 생성 경로를 확인했다. 38개로 확대할 빌더·검사 변경은 WU에 포함되어 있으며, 현재 빌더가 이미 38개를 지원한다는 뜻은 아니다.
- **U2 — 실행/무전송:** Plan 16행의 추출된 최종 ZIP 검사에는 승인 기대값 기준 38개 실행당 한 번의 요청, 무관/비실행 이벤트와 연결 불가·복구 중 무전송이 포함된다. `plugin/app.js`와 `scripts/test-plugin.mjs`에서 기존 `run`/연결 상태 확인, 카탈로그에서 역산하지 않은 기대값, 포함 SDK 및 모의 WebSocket 프레임 확인, 복구 중 무전송과 복구 후 새 실행을 분리한 경로가 확인된다. 기존 도구를 확장할 수 있는 근거이며 이번 후보에서 검사했다는 뜻은 아니다. 이 표면은 Studio의 실제 목록·Windows 키 해석이나 원격 GIMP 동작을 입증하지 않는다.
- **U3 — 교체와 실기기:** Plan 17행은 beta1의 기존 배치를 교체 전에 기록하고, 재배치 없이 기존 제품의 슬롯·액션 유지 및 무해한 기존 버튼 실행을 요구한다. 신규 5개는 식별된 새 ZIP과 지정 Studio/D200H/`mstsc`/GIMP 환경에서 동등한 초기 상태로 키보드 및 버튼의 기대 결과를 각각 확인한다. 이는 슬롯이 사라진 뒤 재배치해 성공한 경우나, 키보드와 버튼이 모두 무반응인 경우를 통과시키지 않는다. 파일 동작은 테스트 이미지의 대화상자를 열고 취소한다. Validator는 Main 요청의 원본 사용자 자료와 전달본을 관찰하며 장치 직접 조작을 주장하지 않는다. 선행 사용자의 전체 33개 정상 보고는 당시 사용자 보고로만 적용된다. 선행 Windows 복사본 해시·키보드 대조 미기재, C3 판정 및 인계 미완료는 선행 Work에 남는다. 새 Work의 관찰을 선행 기록에 소급하거나 선행 보고로 이번 교체 시험을 대체하지 않는다.
- **수동 설치·복구 및 권한:** Plan 21–23행은 승인받을 제안으로 새 이름의 통합 ZIP 한 개만 지정 서버 전달 위치에 놓는 범위를 정한다. Studio를 완전히 종료한 뒤 사용자가 기존 제품 폴더만 탐색 경로 밖에 백업하여 교체한다. 문제 또는 대상 불명 시 중단·기록하고, Studio를 닫고 기존 폴더를 복원하도록 안내한다. 기존 파일 덮어쓰기, 초기 실험 플러그인 변경, 프로필 편집, 자동 Windows 설치, 결과 미상의 자동 재시도, 자료·자격증명 접근, 공개 게시·푸시는 범위 밖이다. U3 미실행이나 실패를 베타 통과로 취급하지 않으며 05/06 최종 대상 관찰과 기술/진행 판단은 각각 Validator와 Main 책임이다.

## 결정

차단할 발견 사항 없음. **Disposition: `READY_FOR_USER_DECISION`**.

다음 책임: **Main(Lead Engineer)**은 이 Plan v1과 한정된 Beta RUN 전달·사용자 설치/검증 범위를 사용자에게 제출해 승인을 받아야 한다. 승인 전 Phase 03으로 진행하지 않는다. 이 결정은 Plan의 기술 검토이며 Plan 또는 효과를 승인하지 않고, 구현·통합·베타·Windows 동작을 수용하지 않는다.

검토는 읽기 전용으로 수행했다. 사용자 폴더에는 접근하지 않았고 Inspector 실행 자료나 프로세스를 남기지 않았다. 비교에 사용한 기존 beta1 보존본과 GIMP 참조 사본은 Main 소유이며 변경하지 않았다. Main은 비교·매핑 근거를 보존하고 해당 자원을 참조하는 후속 의무가 해소될 때까지 보존한다.
