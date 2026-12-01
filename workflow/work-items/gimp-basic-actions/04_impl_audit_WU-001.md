# Phase 04 WU Audit — 기본 GIMP 액션 카탈로그

- **Mode:** `wu_candidate_audit` · WU-01(발행 표기 WU-001), 최초 구현 감사.
- **Subject:** Main(Lead Engineer) 직접 구현 후보 v1, `04_implementation_WU-001.md`(SHA-256 `24320df785d3a464db1a830bc7867f7fcd8ad616f3c2a14e15ca928cbb1effef`). 제품 Git HEAD 없음. `host:.work/gimp-basic-actions/lead-engineer/implementation-v1/`의 `source/` 및 `source.sha256`(목록 SHA-256 `4f75d8bbcc428bc77b48d724e3b08cfd70717fe44ee713164bc79ecf3f806107`), `Ulanzi_gimp-0.1.0-beta1.zip`(SHA-256 `094432e797bba9bcb3435e6234716733cb5b550276e35349db8b067df649425b`), 제품 루트의 대응 소스와 `README.md`·`docs/build.md`를 확인했다. 후보 보고서가 연결한 안내와 제품 진입 안내는 스냅샷 해시 목록 밖이므로 이 감사에서 별도로 읽었다.
- **Basis:** 승인된 `02_plan.md` v2(SHA-256 `8c463ecba356b17cd2bfe6ddef274abe6b2b7123dbd4287d79b1639ddb9265e1`; 승인 근거 `_pipeline_state.json`, `02_plan_review_attempt-002.md`), `03_step_audit_WU-001_attempt-002.md`의 `STEP_DESIGN_PASS`가 식별한 `03_step_WU-01.md`와 `03_validation_contract_WU-001_v2.md`의 C2, 원 계약 `03_validation_contract.md`의 C1·C3. 제품 AGENTS·Architecture 소유 문서, 활성 Profile, Manual60.

## 관찰 및 요구사항 평가

- **C1 / DS-01·03 — 소스, 재생성, 패키지:** 제품 루트에서 원 목록 해시 및 `catalog/`, `plugin/`, `resources/`, `scripts/`의 스냅샷 대응을 확인했다. 스냅샷 빌더를 `/usr/bin/python3`로 실행하여 고정 `common-html` Git 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`로 별도 감사 경로에 재생성했다. `scripts/check-zip.py`가 실제 후보 ZIP과 독립 재생성본의 45개 경로·바이트 일치를 출력했고, 내부 SHA-256 목록은 생산자의 `files.log`와 일치했다. 이 실행에서는 컨테이너 SHA-256도 동일했다. 후보 ZIP에서 안전한 단일 패키지 루트, 중복 및 대소문자 충돌 부재, 5개 SDK JS와 라이선스의 고정 객체 바이트 일치, 34개 별개 PNG 리소스와 참조를 확인했다. 설계표의 33개 ID·분류·이름·기본 키와 `catalog/actions.json`, 생성 매니페스트 및 실행 키 매핑이 대응한다. 매니페스트는 하나의 `Ulanzi_gimp` 카테고리와 분류 접두어, 기본 상태, Windows·D200H·Keypad, 멀티 액션 비활성화를 지정한다. 로드맵이 식별한 원본 데모 ZIP의 폴더·플러그인·액션 ID와 겹치지 않으며 제품 구현은 사용자 설정을 쓰지 않는다. 선택된 시각 참조 화면은 없으며, ZIP 구조와 리소스 확인은 Studio 렌더링이나 실제 목록 발견의 증거가 아니다.
- **C2 / DS-02 — 실행·무전송·복구:** `plugin/app.js:3–10`은 `onRun`에서만 UUID를 조회하고 `WebSocket.OPEN`일 때 단 한 번 `hotkey()`를 호출한다. 보관 요청, 재시도, 대체 키 전송 또는 별도 브리지는 없다. 안내된 `/home/ubuntu/.local/bin/node scripts/test-plugin.mjs`를 실제 후보 ZIP 추출본에 실행했다. 테스트가 카탈로그에서 재생성하지 않은 Step 기대값을 쓰며, HTML 순서대로 번들 SDK와 제품 진입점을 실행해 SDK 호출과 `keylist` 프레임을 각각 확인함을 소스로 확인했다. 결과: 33개 각각 1회, 이동 두 슬롯 각각 1회, `add`·`keydown`·`keyup`·`setactive` 양쪽 상태·외부 및 미등록 UUID에서 0회. 초기 연결 전 및 종료 뒤 핸들러 도달 모의에서 예외·호출·프레임 없음, 연결 사용 가능 상태 복구 뒤 과거 요청 0회 및 새 실행 1회. 제품 핸들러 경계와 SDK ACK를 구분했다. 모의 WebSocket 검사는 자동 재연결, 실제 Studio의 키 해석·포커스 또는 원격 효과를 증명하지 않는다.
- **C3 — 후속 의무:** 이 감사에서는 미실행이며 현재 WU 관찰 실패로 보지 않는다. Phase 06에서 식별된 최종 ZIP으로 사용자 환경의 목록·배치 및 각 항목의 초기 상태와 양성 효과를 입력별로 기록해야 한다. 이전 이동 데모나 이번 C1/C2로 대체할 수 없다. 이번 감사에서 설치, 장치 조작, 사용자 파일 접근, 전달 및 Phase 05/06 판정을 하지 않았다.

## 차단 사항

**P1 — DS-02의 실행 안전 안내가 제품 후보에 없음 (`IMPLEMENTATION_WITHIN_ACCEPTED_DESIGN`).** `03_step_WU-01.md` DS-02는 키가 OS 포커스를 따르므로 사용자가 GIMP 캔버스에 포커스를 둘 책임과 텍스트 입력 중 사용 금지를 알리고, `Ctrl+E`가 이전 대상으로 다시 내보낼 수 있음을 알리도록 요구한다. DS-03은 운영 방법을 제품 안내에 둔다. 하지만 제품 `README.md:3–6`은 배치 및 미검증 사실만 설명하고, `docs/build.md:1–16`과 연결된 `AGENTS.md`는 빌드·환경만 다룬다. `catalog/actions.json`의 `export` 항목에서 생성한 매니페스트 툴팁도 키만 보여 준다. GIMP 포커스를 제품이 확인하지 않는 설계에서 이 안내가 없으면 다른 활성 창이나 텍스트 입력에 키가 적용될 수 있고, 내보내기를 새 대화상자로 오인하면 이전 대상으로 쓰기가 발생할 수 있다. C3의 폐기 가능한 초기 상태는 검증 조건이지 일반 사용 경고가 아니다. Phase 07의 전체 설치·제거·인계 안내를 앞당기라는 뜻이 아니라, 현재 검토된 WU가 약속한 실행 안전 안내가 필요하다는 뜻이다.

**종결 조건:** Main이 사용 전에 제품 진입 안내에서 찾을 수 있는 위치에 GIMP 캔버스 포커스 확인, 텍스트 입력 중 사용 금지, `Ctrl+E`의 이전 내보내기 대상 재사용 가능성을 실제 동작에 맞게 명시하고, 변경된 안내를 후보에 연결한다. 단순한 키 목록이나 ‘실기기 미검증’ 표시는 대체가 아니다. 포커스 감시·파일 접근·대체 단축키를 추가하지 않는다. 변경된 안내와 발견 경로를 직접 확인하는 것으로 이 지적을 검증할 수 있다. 소스·ZIP이 동일하다면 위 C1/C2 증거는 재사용 가능하다.

**Disposition:** `WU_TECHNICAL_NON_ACCEPTANCE`

**Next responsibility:** Main(Lead Engineer)이 승인된 설계 범위 안에서 제품 안내를 보완하고, 변경된 후보/증거를 지정해 새로운 독립 Phase 04 감사를 요청한다. 기존 후보 ZIP·고정 소스·해시 및 고정 SDK는 Main 소유로 후속 관찰과 증거 보존까지 유지한다. 독립 재생성본·추출본·비교 로그는 감사 실행용 중복 자료이며, 이 기록에 관찰을 보존한 뒤 이 감사의 `host:.work/gimp-basic-actions/inspector/impl-v1/`만 정리할 수 있다.
