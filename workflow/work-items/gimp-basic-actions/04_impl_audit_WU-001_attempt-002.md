# Phase 04 WU 재감사 — 기본 GIMP 액션 카탈로그

- **Mode:** `wu_candidate_audit` · WU-01(발행 표기 WU-001).
- **Subject:** Main(Lead Engineer)의 구현 후보 v2, `04_implementation_WU-001_v2.md`(SHA-256 `8183ab3c0c1195d2e436052d199c07bcee22ad2b47bc0d12ba3a4dfec7276bc9`)와 제품 루트 `README.md`(SHA-256 `f12dfdca6be0a57b300f7e2a5fa97e20ea3a4c4daecde58ede30423250f52006`), 아래 식별한 소스 및 ZIP. 제품 Git HEAD는 아직 없다.
- **Basis:** 사용자 승인 기록 `_pipeline_state.json`이 연결하는 `02_plan.md` v2(SHA-256 `8c463ecba356b17cd2bfe6ddef274abe6b2b7123dbd4287d79b1639ddb9265e1`)와 `03_step_audit_WU-001_attempt-002.md`의 `STEP_DESIGN_PASS`. 현재 `03_step_WU-01.md`, `03_validation_contract.md`(C1·C3), `03_validation_contract_WU-001_v2.md`(C2)의 해시는 해당 Step 판정에 기록된 값과 각각 일치했다. 제품 AGENTS·Architecture 소유 문서, 활성 Profile, Manual60을 적용했다.
- **Predecessor / 재감사 사유:** `04_impl_audit_WU-001.md`의 `WU_TECHNICAL_NON_ACCEPTANCE` 및 P1. 이번에는 제품 진입 안내가 사용자에게 요구된 주의사항을 실제로 제공하는지, 그 변경이 이전 패키지 관찰에 영향을 주는지 새로 판단했다.

## 요구사항과 관찰

- **DS-02·DS-03 / 선행 P1 종결:** 제품 루트 `README.md:3–8`에서 카테고리와 버튼 배치 안내에 이어 **버튼을 누르기 전에** 절을 바로 찾을 수 있다. 10행은 `mstsc`를 활성화하고 원격 GIMP 캔버스 포커스를 확인하라고 하며, 플러그인이 포커스를 감지하지 못해 현재 입력을 받는 창으로 단축키가 간다는 한계를 밝힌다. 11행은 텍스트 도구와 파일 이름·검색 칸에 입력 중일 때 Deck 버튼을 사용하지 말라고 명시한다. 12행은 `Ctrl+E`가 이전 대상으로 즉시 다시 내보낼 수 있음을 설명하고, 대상을 바꾸려면 GIMP의 ‘다른 이름으로 내보내기’를 사용하며 시험은 폐기 가능한 이미지와 테스트 폴더에서 하도록 안내한다. Step의 키 매핑과 일치하며 키 요청에 포커스 감시나 대체 키를 추가하지 않았다. README는 최종 패키지의 실기기 검증을 별도로 남기고, 연결한 `AGENTS.md`와 `docs/build.md`가 실제로 존재한다. 이는 실행 전에 사용자에게 필요한 안내를 제공하며 실기기 지원 확정이나 전체 인계 문서의 완료를 주장하지 않는다.
- **후보 동일성:** v1 기본 보고서 `04_implementation_WU-001.md`의 SHA-256 `24320df785d3a464db1a830bc7867f7fcd8ad616f3c2a14e15ca928cbb1effef`가 선행 판정과 일치했다. `host:.work/gimp-basic-actions/lead-engineer/implementation-v1/`의 `source.sha256`(SHA-256 `4f75d8bbcc428bc77b48d724e3b08cfd70717fe44ee713164bc79ecf3f806107`)을 기준으로 현재 제품과 보존 `source/` 양쪽의 `catalog/`, `plugin/`, `resources/`, `scripts/`에서 전체 40개 파일 경로 및 개별 SHA-256이 모두 일치함을 읽기 전용으로 확인했다. `Ulanzi_gimp-0.1.0-beta1.zip`의 SHA-256은 선행 판정과 같은 `094432e797bba9bcb3435e6234716733cb5b550276e35349db8b067df649425b`다. 내부 45개 파일 경로 및 내용 해시도 `files.log`의 45개 해시 행과 일치했다. `scripts/build-plugin.py:19–69`의 빌드 입력에 README가 없고 실제 ZIP에도 없다. 안내 보완으로 관찰된 패키지, 실행 경로 및 검사 코드가 달라지지 않았다.
- **C1 / DS-01·03:** 동일 ZIP에 대한 선행 독립 감사의 고정 SDK `79de0b0b087546e684afd23f97223f7a7bc392da` 기반 재생성 및 45개 경로·바이트 대조를 재사용한다. 그 감사의 경로 안전성, 매니페스트·아이콘·SDK 참조, 33개 설계표 대응, 기존 데모와의 ID 분리 관찰은 현재 후보에도 적용된다. 현재 빌더의 단일 폴더와 고정 SDK Git 객체 입력도 확인했다. Linux의 패키지 검사이며 Studio 렌더링이나 목록·배치에 대한 증거는 아니다.
- **C2 / DS-02:** 현재 `plugin/app.html:5–11`, `plugin/app.js:3–10`과 `scripts/test-plugin.mjs`를 확인했다. 실제 SDK 뒤에 제품 진입점을 불러오고 `onRun`에서 아는 UUID와 열린 소켓에 한해 한 번 호출한다. 검사는 별도로 전사된 키를 오라클로 쓰고 SDK 호출과 핫키 프레임을 모두 비교한다. 동일 ZIP 추출본에서 선행 독립 감사가 관찰한 33개 요청 각 1회와 두 슬롯 각 1회, 미등록·비실행(활성/비활성 포함)에서 0회, 연결 전·종료 뒤 무전송·무예외, 복구 시 과거 요청 0회와 새 요청 1회를 재사용한다. README가 이 경로에 관여하지 않아 재생성·모의 실행을 반복하지 않았다. 모의 관찰은 자동 재연결, 실제 키 해석, 포커스 또는 원격 GIMP 동작을 증명하지 않는다.
- **C3:** 이번 감사에서 미실행이다. 승인된 Plan대로 Phase 06에서 식별된 최종 ZIP으로 목록·배치, 항목별 동등한 초기 상태 및 키보드·D200H 각각의 양성 결과를 사용자 환경에서 관찰해야 한다. 선행 이동 데모나 C1/C2로 대체할 수 없으며 수정키·특수키의 원격 효과는 미확인이다.

**Findings:** 선행 P1은 종결됐다. 현재 WU 기술 수용을 막는 추가 결함이나 필수 증거 공백은 확인되지 않았다.

**Disposition:** `WU_TECHNICAL_PASS`

**Next responsibility:** Main(Lead Engineer)이 이 판정을 현재 후보에 연결하고 별도의 Phase 05 최종 대상 관찰과 Main 결정을 준비한다(Profile/승인 Plan). 이 판정은 Phase 05/06 결정, 전달·설치 또는 실기기 지원 확정이 아니다. 이번 감사는 별도 scratch·프로세스를 남기지 않았고, 판정 발행 외 파일 변경, 설치, 사용자 자료·Windows·장치 접근, 외부 전달을 하지 않았다. `host:.work/gimp-basic-actions/lead-engineer/implementation-v1/`의 후보·스냅샷·해시 및 고정 SDK는 Main이 후속 관찰에 사용하며, 필요한 증거를 보존하고 더 이상 사용하는 작업이 없음을 확인한 뒤 중복 실행 자료를 정리한다.
