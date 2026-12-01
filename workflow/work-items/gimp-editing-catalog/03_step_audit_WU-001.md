# WU-01 — Phase 03 독립 설계 감사

- Mode: `step_design_audit` (첫 감사). 대상은 `03_step_WU-001.md` v1 (`ea46336869a423a7286bc86a9bea356469a23dd814d530b79b3115c5d678a40a`) 및 `03_validation_contract.md` v1 (`c850e1c4b0ae6c760ee43857fc010b65a65cf2ad43aa3c96a9cae40ae8284068`).
- 기준은 `01_conception.md` v1, `02_plan.md` v1 (`fc04c67ed845127382a9b209510afd875d9718be85f22c8b1d60976d1a6daef3`), 그 바이트의 `02_plan_review.md` `READY_FOR_USER_DECISION`, `_pipeline_state.json`의 후속 사용자 Plan/Beta RUN 승인, 제품 AGENTS 및 Architecture 기준, 활성 Profile과 Manual 40/60이다. 소스는 호스트에 결합된 독립 제품 `project/`의 HEAD 없는 현 작업 트리이다. 구현·후보 ZIP 수용, Windows 키 해석, 실제 배치 보존, 전달 및 실기기 성공은 이 감사의 판정 대상이 아니다.

## 요구별 평가

- **C1 — 호환성과 재현.** 선행 `gimp-workflow-actions/06_delivery.md`가 식별한 Main 보존 `0.2.0-beta1` ZIP에서 SHA-256 `26f337436b964c8b1045d7c0dce05f77628c3150bdb8333d410798a1ebd89724`를 확인했다. 현 `scripts/build-plugin.py`의 `files()`와 고정 common-html `79de0b0b087546e684afd23f97223f7a7bc392da`에서 메모리로 재생성한 50개 내부 경로·바이트가 모두 일치했다. 폴더 `com.ulanzi.ulanzigimp.ulanziPlugin`, UUID `com.ulanzi.ulanzistudio.ulanzigimp`, 기존 고유 액션 38개와 D200H/Keypad·멀티액션 비활성, 신규 접미사 8개의 기존 ID 비충돌을 확인했다. DS-01/02 및 C1은 재현성 대조와 구판 호환성 대조를 구분하며, C2는 보존된 실행 매핑을 별도 확인한다. 현 `check-update.py`는 선행 33→38 전용이므로 그대로는 새 비교 증거가 아니며 설계는 그 갱신을 요구한다. 선행 사용자 보고는 구판에 고유하며 이번 후보의 호환 증거가 아니다.
- **C2 — GIMP 매핑과 Studio 요청의 구분.** `host:.work/gimp-basic-actions/lead-engineer/reference/`의 GIMP 3.2.2 소스에서 `tools-actions.c:314–320,346–365`의 `less/greater` (도구 불투명도 −1/+1), `backslash` (크기 기본값), `bracketleft/bracketright` (크기 −1/+1), `layers-actions.c:556–570`의 `Prior/Next` (같은 그룹 수준에서 위/아래 선택), `view-actions.c:210–215`의 `<primary>T` (선택 테두리 표시)를 대조했다. DS-01의 `Shift+,`/`Shift+.`는 미국 배열의 조합, `PgUp`/`PgDown`은 Qt 표기를 참고한 가설이다. 기존 `[`/`]`가 아니라 새 요청 후보인 이 리터럴들과 `\`, 그리고 `Ctrl+T`도 실제 Studio→RDP 전달 결과로 간주하지 않는다. 고정 SDK의 `js/ulanziApi.js:326–329`는 문자열을 `keylist`로 넘길 뿐이며 제품 `plugin/app.js`는 `onRun`에서 등록 UUID·OPEN 확인 후 한 번만 호출한다. 현 빌더는 새 기호/Page 표기를 거부하므로 제한적 확장이 필요하다. 추출된 HTML·SDK·런타임, 별도 전사 기대치, 실제 등록 핸들러에서의 호출/프레임과 연결 복구 관찰은 전송 계약을 확인할 수 있는 설계다. 이 증거로 Windows 해석을 대신할 수 없다.
- **C3 — 실기기 비교와 복구.** 교체 전후 슬롯–액션을 재배치 전에 비교하고 기존 무해한 버튼 구동을 별도 관찰한다. 같은 시작 상태에서 키보드와 Deck 각각의 양성 결과, 원본 자료와 후보 동일성, 사용자만 설치·시험하고 Validator는 자료만 관찰한다는 구분이 있다. 불투명도 49/51과 레이어 불투명도 유지, 선택 테두리의 숨김 및 같은 원래 경계 복귀(사라짐만으로는 불가)는 단순 무반응과 구별된다. 실제 설치 위치 및 기호의 배열·실제 누른 키 기록은 승인 Plan C3에 따라 유지한다. DS-02는 해시·경로 불명 또는 슬롯 차이에서 중단하고, 변경 슬롯을 누르거나 재배치하지 않으며, 필요시 Studio 완전 종료 후 이전 제품 폴더만 복원하도록 한다. 기존 폴더는 탐색 경로 밖에 백업한다. 폐기용 이미지·레이어만 사용하고 자동 재시도·동시 대체 입력·프로필 편집은 없다. 복구 절차를 실기기에서 수행하거나 성공을 확인하지 않았다. 아래 관찰 조건은 C3의 동작 구별을 충족하지 못한다.

## P1 — C3 양성 결과가 다른 실제 GIMP 동작에도 성립함

`03_validation_contract.md:11,13–14`는 승인 Plan C3(인접 레이어 선택, 정확한 한 단계 크기 조절 및 기본값 복원)의 위양성을 허용한다.

1. 세 레이어의 가운데에서 시작하면 인접 위/아래가 곧 맨 위/맨 아래다. GIMP `layers-actions.c:544–570`의 `Home`/`End`(맨 위/맨 아래 선택)도 같은 레이어를 선택하고 순서와 픽셀을 유지한다. 키보드 `Page Up`/`Page Down`은 맞고 Deck이 `Home`/`End`를 보내도 두 결과가 모두 통과한다. 각 방향에서 기대하는 인접 레이어가 그 방향의 끝 레이어와 달라야 하며, 정확히 그 인접 ID/이름으로 선택이 이동해야 한다. 예를 들어 같은 수준의 고유 이름 레이어 다섯 개에서 중앙 하나를 선택하면 양 방향 모두 구별할 수 있다.
2. 크기 증감의 시작값이 단지 기본값과 다르기만 하면 기본값 복원도 1 차이일 때 증감처럼 보인다. 반대로 복원에서 차이 1만 제외하면 `{`/`}`의 ±10 동작(`tools-actions.c:366–373`)이 기본값에 정확히 10 차이인 허용 시작값에서 복원과 같은 결과를 낸다. 증감은 기본값 복원이 ±1 기대값을 만들지 않는 시작값으로, 복원은 실제 다른 크기 조절로는 같은 결과가 나오지 않도록 기준값과 시작값을 정해야 한다. 예를 들어 범위 끝이 아닌 알려진 기본값과 ±1·±10에 해당하지 않는 오프셋을 써서 구별할 수 있다.

**해소 기준:** 위 오동작으로는 통과하지 않는 양성 판정 조건을 successor 검증 계약에서 확인할 수 있어야 한다. 정확한 레이어 신원·순서/픽셀 불변, 크기의 시작값·결과값, 키보드와 Deck별 동등한 초기 조건은 유지한다. 로컬 프레임, 입력했다는 보고, 두 결과가 같다는 보고만으로 대체하지 않는다. 여기서 요구하는 것은 관찰 설계의 교정이며 Phase 03에서 실기기 실행을 요구하지 않는다.

## 결정 및 인계

**Disposition: `STEP_DESIGN_NON_ACCEPTANCE`.** `DESIGN_OR_BASIS_RETURN`: Main(Lead Engineer)이 승인 Plan 범위에서 C3 기준을 바로잡은 successor를 작성하고 이번 기준·결정을 보존하여 fresh 설계 감사에 제출한다. 설계 기준의 결함이며 새 Plan 승인이나 효과 권한 확대 요청이 아니다.

Inspector는 읽기 전용 검사만 했고 scratch·생성 ZIP·남은 프로세스가 없다. 기존 기준본 `host:.work/gimp-workflow-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.2.0-beta1.zip`, 소스 사본 `host:.work/gimp-basic-actions/lead-engineer/reference/`, 고정 SDK `host:.work/setup-gimp/project-foundation/initial-host/sdk/common-html`은 그대로 남아 있다. Main이 필요한 증거를 보존하고 이 Work 및 선행 Work의 비교·빌드·참조 의존성이 끝난 뒤에만 정리를 판단한다.
