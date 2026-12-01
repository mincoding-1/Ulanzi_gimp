# Phase 03 Step Audit — 기본 GIMP 액션 카탈로그

- **Mode:** `step_design_audit`
- **Subject:** `03_step_WU-01.md` v1 (`5effa370099e79f200031dc1fe56b083d208489ef9577ac2d29865ab7556c1df`) + `03_validation_contract_WU-001_v2.md` (`18c069b223af93afc3dc55bce2ff67c05c7b61e7575c59a9e01349e7dfcef4cb`). 해시는 SHA-256이다. v2가 C2를 대체하며 C1, C3과 C3 초기 상태·기대 결과표는 `03_validation_contract.md` (`dd2e60c3821f478e7de4e02a3d506b4a5178dd23b02cc1eb9d9680c9287b5199`)를 그대로 적용한다. WU-001은 같은 WU-01의 발행 표기다.
- **Basis:** `01_conception.md`와 `02_plan.md` v2 (`8c463ecba356b17cd2bfe6ddef274abe6b2b7123dbd4287d79b1639ddb9265e1`), `02_plan_review_attempt-002.md`, `_pipeline_state.json`에 기록된 Plan v2 및 Beta RUN 전달 범위 사용자 승인, 제품 AGENTS·Architecture 소유 문서·로드맵, 활성 Profile 및 Manual40/60. 제품 Git에는 아직 HEAD 커밋이나 카탈로그 구현이 없다.
- **Predecessor:** `03_v1_review_return.md`는 v1 비수용 반환과 경로 거절을 보존한 Main 기록이다. 공식 선행 Step Decision은 없다. 이번 새 평가의 근거 변경은 C2의 활성화·연결 불가·복구 관찰 추가이며, 번호 정규화는 기술 변경이 아니다.

## 요구사항과 근거

- **DS-01/02 — 카탈로그와 기본 키:** DS-02에서 분류별 11/7/5/4/4/2개, 총 33개 고유 ID를 확인했다. `host:.work/gimp-basic-actions/lead-engineer/reference/`의 GIMP 3.2.2 도구 등록 및 `app/actions`에 해당하는 로컬 사본의 기본 가속키를 매핑표와 대조했다. 다시 실행 `<primary>Y`, 확대/축소 `plus`/`KP_Add` 및 `minus`/`KP_Subtract`, 100% `1`, 맞추기 `<primary><shift>J`, 내보내기 `<primary>E`가 포함된다. `Shift+=`와 `-`는 Studio 후보 표기이지 원격 전달 증거가 아니다. SDK 문서의 Keypad/D200H·상태 아이콘·카테고리 및 Windows `Ctrl+C` 예와, 로드맵 해시와 일치하는 로컬 0.0.1 데모 ZIP의 매니페스트/HTML/`onRun` → `hotkey("M")`을 확인했다. 제품 폴더와 플러그인/액션 ID는 데모와 분리된다. 테스트 후보 노출과 실기기 지원 주장을 구분하며, 목록 발견·수동 배치는 C3에서 확인한다. 데모 사용자 보고는 `M`에만 적용된다.
- **C1 / DS-03 — 전달물 추적:** `host:.work/setup-gimp/project-foundation/initial-host/sdk` 및 `common-html`의 HEAD를 각각 `550ab80c69285ecf259bd494a7fff767c14f0c0f`, `79de0b0b087546e684afd23f97223f7a7bc392da`로 확인했고, 후자의 커밋 트리에 5개 JS와 라이선스가 있다. 고정 객체에서 읽고 새 경로에 재생성한 ZIP의 전체 내부 경로·내용을 비교하므로 우연히 유효한 다른 ZIP을 수용하지 않는다. 안전 경로·중복·33개 후보·매니페스트와 리소스 참조 검사 및 Phase 05 확인본과 Beta ZIP 해시 연결도 유지된다. 파일 수준 검사는 실제 Studio 로딩을 증명하지 않는다.
- **C2 / DS-02 — 실행·무전송·복구:** 고정 `common-html/js/ulanziApi.js`에서 메시지 ACK(126–132행)와 이벤트 전달(149행), `send`의 소켓 존재 확인만 있는 전송(235–252행), `hotkey`의 `keylist` 위임(326–329행), `onRun`/`onSetActive`의 별도 등록(676–698행)을 확인했다. 따라서 소켓이 존재한다는 사실만으로 전송 가능하지 않고, 비실행 이벤트의 ACK를 핫키로 셀 수도 없다. v2는 최종 ZIP의 진입점과 실제 SDK를 구동해 설계표에서 별도 전사한 키를 액션마다 확인한다. 두 슬롯의 동일 액션은 실행당 한 번, 외부 UUID·등록·키다운/업·활성/비활성은 핫키 호출과 프레임 모두 0이어야 한다. 연결 전과 종료 후에는 제품의 등록 핸들러에 도달한 실행을 별도로 모의해 SDK 호출·전송 시도·예외가 없는지 확인한다. 닫힌 소켓에 가짜 수신 메시지를 넣었을 때의 SDK ACK와 혼동하지 않는다. 연결 사용 가능 상태로 돌아왔을 때 과거 요청이 나가지 않고 새 요청만 한 번 나가야 하므로, 무전송처럼 보였던 지연·재생과 이후 실행까지 막는 구현을 구분한다. 자동 재연결이나 Windows 키 해석을 증명하는 검사는 아니다. v1의 C2 지적은 설계 기준에서 해소됐다.
- **C3 — 사용자 실기기의 양성 결과:** Windows 11 Studio 3.4.16·D200H·`mstsc`·GIMP 3.2.2에서 ZIP 해시, 목록 및 배치를 확인하고, 항목마다 키보드와 버튼 각각 동등한 초기 상태에서 기대 결과를 관찰한다. 예를 들어 다시 실행은 취소 직후 표시를 복원하고, 붙여넣기는 준비한 표시 픽셀이 나타나야 한다. 파일 동작은 폐기 가능한 이미지·경로의 대화상자에서 확인하고 저장/내보내기를 확정하지 않는다. 무동작 일치·미실행은 통과가 아니며, 제외나 지원을 정하는 근거도 미실행 자체에서는 얻을 수 없다. Validator는 승인된 범위의 원본 사용자 결과와 ZIP 식별자를 관찰하며 장치를 대신 조작하지 않는다. 승인된 Plan의 실패·보류 및 변경본 재검증 기준은 유지된다.

**Findings:** 설계 수용을 막는 결함이나 필수 관찰 기준 누락 없음. 이번에는 소스·문서·기존 데모 ZIP을 읽기 전용으로 확인했다. 제품 구현, 새 ZIP 검사, 설치, 실기기 조작 또는 전달을 수행하거나 승인하지 않았다. C1/C2 실제 관찰과 C3 실기기 결과는 후속 단계 의무다.

**Disposition:** `STEP_DESIGN_PASS`

**Next responsibility:** Main(Lead Engineer)이 승인된 Plan과 여기서 식별한 Step/계약 조합을 기준으로 Phase 04 구현 및 후보 검사를 진행한다. 이 판정은 Phase 04 기술 감사, Phase 05/06의 관찰과 Main 결정, 또는 사용자 실기기 성공을 대신하지 않는다.
