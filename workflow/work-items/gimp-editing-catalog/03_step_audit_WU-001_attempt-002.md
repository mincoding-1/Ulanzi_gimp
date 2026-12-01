# WU-01 — Phase 03 독립 설계 재감사 (attempt-002)

- Mode: `step_design_audit`. 대상은 WU-01(발행 WU-001)의 변경 없는 `03_step_WU-001.md` v1 (`ea46336869a423a7286bc86a9bea356469a23dd814d530b79b3115c5d678a40a`)과 후속 `03_validation_contract_WU-001_v2.md` (`2a64cae263e620e3d8c1e8881f7864554db5bf1ec5076f3dcf17127cee59e84a`)이다. 후속 계약은 `03_validation_contract.md` v1 (`c850e1c4b0ae6c760ee43857fc010b65a65cf2ad43aa3c96a9cae40ae8284068`)의 C1·C2, C3 공통 조건과 불투명도·테두리 행을 유지한다.
- 기준: `01_conception.md` v1, `02_plan.md` v1 (`fc04c67ed845127382a9b209510afd875d9718be85f22c8b1d60976d1a6daef3`), 이 Plan의 `02_plan_review.md`와 `_pipeline_state.json`에 기록된 후속 사용자 Plan/Beta RUN 승인, 제품 AGENTS 및 Architecture 기준, 활성 Profile과 Manual40/60. 검토 소스는 독립 제품 `project/`의 HEAD 없는 작업 트리다. 직전 `03_step_audit_WU-001.md`는 `STEP_DESIGN_NON_ACCEPTANCE`; 재감사 사유는 P1 위양성을 막는 C3 세 행의 실질 변경이다. 구현 수용, 실제 설치·배치 보존, Studio/RDP 키 해석, 전달 및 기기 동작 성공은 판정하지 않는다.

## C3 변경과 P1 해소

- **크기 증감과 복원 (`v2:7–8`).** GIMP 3.2.2 참조 `tools-actions.c:346–373`에서 `backslash`는 기본값 복원, `[`/`]`는 ±1, `{`/`}`는 ±10이다. 고정 브러시에서 GUI로 기본값 `D`를 먼저 식별하고, 시작값 `S`를 `|S−D| > 10`이면서 양 방향 ±10이 허용되는 범위에 둔다. 따라서 ±10이 범위 끝에 잘려 ±1처럼 보이지 않고, 복원값도 ±1이나 ±10 결과와 겹치지 않는다. 예를 들어 `D=50`, `S=70`이면 69/71만 증감 양성이고 60/80, 50, 무반응인 70은 다르다. 복원은 키보드와 Deck 각각 서로 다른 두 시작값에서 정확히 `D`로 돌아와야 한다. 예의 30에서도 20/29/31/40, 무반응인 30은 50과 다르다. 조건에 맞지 않으면 다른 테스트 브러시를 쓰므로 범위 끝이나 맞지 않는 초기값을 합격으로 세지 않는다. 이 비교는 판정 조건의 검산이지 실제 GIMP 실행 결과가 아니다.
- **인접 선택 (`v2:9`).** GIMP 3.2.2 참조 `layers-actions.c:544–570`은 `Home`/`End`의 끝 레이어 선택과 `Prior`/`Next`의 같은 그룹 수준 인접 선택을 구분한다. 고유 이름 일반 레이어 다섯 개에서 매번 C만 선택하고 위/아래의 정확한 단독 선택 B/D, 순서·픽셀 불변을 요구한다. 처음/끝인 A/E나 그대로인 C는 양성이 아니다. 순서를 바꾸는 동작이나 다중 선택도 통과하지 못한다. `Home`/`End`는 구별해야 할 오동작의 예이지 추가 전송·실행 지시가 아니다.
- **유지 조건과 효과.** v1의 불투명도 50→49/51 및 크기·레이어 불투명도 불변, 같은 선택 경계의 숨김→복귀(사라짐만으로는 불가)는 유지된다. 승인 Plan C3에 따라 실제 설치 위치, 복사본 해시, 기호 시험의 배열과 실제 누른 키를 식별하고, 재배치 전에 슬롯–액션을 비교한다. 불명·불일치 시 중단하며 일치할 때만 기존 무해한 버튼을 별도 확인한다. 신규 항목은 동등한 초기 상태에서 입력원별 양성이 필요하고 미실행·무반응 일치는 성공이 아니다. GUI 기본값 확인, 크기 재설정 및 레이어 준비는 폐기용 이미지에 한정된 사용자 시험 준비다. 사용자만 수동 교체·기기 시험을 하고 Validator는 지정된 사용자 원본 자료·ZIP을 관찰한다. DS-02 복구와 비재시도 경계, 기존 ZIP 비덮어쓰기, 프로필·단축키 미변경, 별도 브리지·상태 읽기 없음에 새 효과나 권한 확대가 없다. 직전 P1은 해소됐다.

## C1·C2 유지 근거

- **C1.** 지정 호스트에서 `/usr/bin/python3 -B`로 Main 보존 0.2.0 기준 ZIP의 SHA-256 `26f337436b964c8b1045d7c0dce05f77628c3150bdb8333d410798a1ebd89724`를 확인하고, 현 `scripts/build-plugin.py`의 `files()`와 고정 common-html 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`로 내부 50개 경로·바이트를 메모리에서 대조해 모두 일치했다. 기존 38개 UUID는 고유하고 신규 접미사 8개와 충돌하지 않으며 D200H/Keypad·멀티액션 비활성 제약이 확인됐다. 계약은 후보 재현성, 구판 호환성, 참조/입력 의미를 별도로 검사한다. 현 `check-update.py`는 33→38용이므로 향후 38→46 검사로 갱신할 대상이며 후보 증거가 아니다.
- **C2.** 현 빌더는 새 기호/Page 문자열을 그대로 허용하지 않아 DS-02의 제한적 확장이 필요하다. `plugin/app.js:3–8`은 등록 UUID와 OPEN 상태에서만 한 번 요청하고 SDK `js/ulanziApi.js:326–329`는 문자열을 `keylist`로 전달한다. 현 `scripts/test-plugin.mjs`에는 후보 HTML의 스크립트 로드, 별도 기대 매핑, SDK 호출·프레임 계측과 연결 전·후/복구 및 비실행 조건을 확인하는 경로가 있다. 기존 C2 계약은 새 46개 매핑으로 이를 갱신하고 모든 액션에서 요청 수와 부정 경로를 구별하도록 한다. `Shift+,`/`Shift+.`는 미국 배열 기준, `PgUp`/`PgDown`은 후보 표기일 뿐이며 GIMP 가속키 근거와 로컬 요청 검사는 Studio/RDP 해석의 증거가 아니다. C3 변경은 전송 코드나 증거의 적용 범위를 바꾸지 않는다.

## 결정 및 인계

**Disposition: `STEP_DESIGN_PASS`.** 차단 결함 없음. 다음 책임은 Main(Lead Engineer)에게 있다. 이미 승인된 Plan 범위에서 이 Step과 v2 및 유지된 v1 계약으로 Phase 04 후보를 직접 구현하고 개발 증거를 제시한다. 최종 ZIP의 Phase 05 관찰, 실제 환경의 Phase 06 관찰과 각 Main 판단은 남아 있다.

읽기 전용 점검으로 Inspector scratch, 생성 ZIP, 잔여 프로세스는 없다. Main 보존 `host:.work/gimp-workflow-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.2.0-beta1.zip`, GIMP 참조 `host:.work/gimp-basic-actions/lead-engineer/reference/`, 고정 SDK `host:.work/setup-gimp/project-foundation/initial-host/sdk/common-html`은 변경하지 않았다. Main이 이번·선행 Work의 필요한 증거를 보존하고 구판 비교·소스 참조·재현 빌드 의존성이 끝난 뒤에만 해당 자원의 정리를 판단한다.
