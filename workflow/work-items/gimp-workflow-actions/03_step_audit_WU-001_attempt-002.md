# WU-001 — Phase 03 설계 재감사 (attempt 002)

- Mode: `step_design_audit`. WU-01(WU-001), 독립 재감사. 직전 결정은 `03_step_audit_WU-001.md`의 `STEP_DESIGN_NON_ACCEPTANCE`. 재감사 사유는 P1에 대응한 U3 시험표의 실질 변경이다. 이전 결정 및 그 근거는 보존한다.
- 대상(SHA-256): `03_step_WU-001.md` v1 `dcbb877d6df4d1dcf10d2942592e58fc1f444f9e816a9721444c6068d131c9d4`; `03_validation_contract_WU-001_v2.md` `b2d19820826b2b5bf39b526d6227e85c1cc7c83bd8c58aa8e6f95f4bba398b19`; `03_validation_contract.md` v1 `ab1e873b0c1224709f8d8bcdd2515dcd2c478601eff00e11f48d4f091ce7edfd`의 U1/U2 및 U3 식별·교체·배치 보존·관찰 요건을 유지하되 U3의 신규 5개 시험표만 v2로 대체한다.
- 근거: `01_conception.md` v1, `02_plan.md` v1(SHA-256 `048f58cae21624b09988c17d3f91b7c7816e96431986b9f6010a4747067cdc7e`), 동일 Plan의 `02_plan_review.md`, `_pipeline_state.json`에 기록한 사용자 Plan 및 한정 Beta RUN 승인, 제품 AGENTS 및 Architecture 기준, 활성 Profile/Manuals 40·60. 호스트 `/home/ubuntu/dev/Ulanzi_Plugins/gimp`, 제품 `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`의 커밋 전 작업 트리를 읽었다.

## 요구별 평가

- **U1 / DS-01·02:** 선행 `gimp-basic-actions/05_request.md`와 `06_delivery.md`가 식별한 로컬 beta1의 SHA-256이 Plan의 `094432e797bba9bcb3435e6234716733cb5b550276e35349db8b067df649425b`와 일치하며 선행 소스 체크섬도 현재 파일과 일치했다. 현재 `build-plugin.py`의 33개 제한과 고정 SDK, `check-zip.py`의 안전 경로·바이트 대조를 직접 확인했다. 기존 식별자, 33개 액션/자원 보존과 5개만 추가하는 계약은 유지된다. 최초 감사의 45개 내부 파일 일치 관찰은 이 동일 기준본의 근거로만 재사용하며, 38개 후보의 재현이나 비교 검사가 이미 성공했다는 뜻은 아니다.
- **U2 / DS-01·02:** 변경 없는 `plugin/app.js`와 고정 HTML SDK 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`의 `onRun`/`hotkey`를 대조했다. 등록 UUID와 OPEN 조건 아래 매핑의 `keylist`를 보내는 경로이며, 포함 SDK로 호출과 프레임을 확인하는 기존 `scripts/test-plugin.mjs`의 해시도 최초 감사와 일치한다. 독립 기대값을 38개로 확대하고 무관·비실행·연결 불가·복구 무재전송 조건을 유지하는 검증 의무는 그대로다. GIMP 기본 키 정의와 모의 Studio 요청은 Windows 해석이나 원격 발동 증거가 아니다.
- **U3 / 유지 범위:** 식별된 ZIP과 Studio 3.4.16·Windows 11·D200H·`mstsc`·GIMP 3.2.2에서 사용자 수동 교체 전후 슬롯–액션을 재배치 전에 대조하고 기존 무해한 버튼 실행을 확인한다. 선행 33개 정상 사용자 보고는 새 교체의 증거가 아니다. 사용자가 관찰한 원본 결과와 해당 ZIP을 Validator가 대조하며 직접 조작을 주장하지 않는다.
- **U3 / 색상 및 빠른 마스크:** GIMP [`GIMP_3_2_2`](https://github.com/GNOME/gimp/tree/GIMP_3_2_2/app) `actions/context-actions.c:46–56`, `actions/context-commands.c:85–105`, `core/gimpcontext.c:2473–2518`에서 `D`가 검정/흰색을 설정하고 `X`가 기존 쌍을 바꿈을 확인했다. v2:9–10의 빨강/파랑에서 파랑/빨강, 검정/흰색, 무변화는 서로 구별된다. `actions/quick-mask-actions.c:50–55`의 `Shift+Q`는 토글이다. 작은 선택이 있고 마스크가 꺼진 시험 상태에서 켜짐과 다음 입력의 꺼짐을 모두 확인하고, 두 입력 수단 사이의 시작 상태를 복원한다. 양쪽 무반응은 통과가 아니다.
- **U3 / 저장·내보내기(P1):** `actions/file-actions.c:135–178`의 키/모드 정의와 [`actions/file-commands.c:264–389`](https://github.com/GNOME/gimp/blob/GIMP_3_2_2/app/actions/file-commands.c#L264-L389)를 대조했다. v2:12의 저장 이력이 있는 수정된 로컬 XCF에서 `Ctrl+S`는 기존 파일에 저장(미수정 시 통상 무대화상자)하지만 `Ctrl+Shift+S`는 저장 파일 선택기를 연다. v2:13은 같은 열린 테스트 이미지에서 기존 PNG 대상이 등록됐음을 메뉴로 확인한다(`file-actions.c:269–273,314–320`). 대상이 없을 때만 일반 Export가 Export As 선택기로 떨어지는 분기가 문제였으며, 대상이 있는 시험 상태에서는 `Ctrl+E`가 기존 PNG에 마지막 설정으로 재내보내기를 시도하고 `Ctrl+Shift+E`가 파일 선택기를 연다. 옵션만 열림, 즉시 파일 변경 또는 양성 결과 없음은 불합격/확인 불가다. 두 입력은 동등한 시작 상태에서 개별 기록한다. 따라서 기존의 Shift 누락 오판 경로가 닫혔다.
- **U3 / 효과 경계:** XCF/PNG 준비는 신규 폐기용 시험 파일과 전용 임시 폴더로 한정하고 이름과 경로를 먼저 확인한다(v2:12–15). Shift가 빠져 직접 쓰기가 발생할 수 있으나 기존 작업물에는 닿지 않으며, 성공 경로는 파일 선택기 확인 후 취소다. 예기치 않은 저장은 중단·보고하고 결과 불명 시 자동 재시도하지 않는다. 수동 교체/원복, 다른 플러그인·사용자 프로필 비변경 및 공개 배포·푸시 제외 범위도 유지한다. 이 평가는 소스 분기와 시험 설계의 구별력 확인이지 실제 파일 동작 또는 Windows 조작 관찰이 아니다.

## 결정

**Disposition: `STEP_DESIGN_PASS`.** 직전 P1은 현행 기준에서 해소됐다. 새 차단 발견 사항은 없다. 다음 책임은 **Main(Lead Engineer)**이 승인된 Plan 및 이 설계/검증 기준으로 Phase 04 구현·개발 검사를 수행하고 식별된 후보의 독립 WU 감사를 받는 것이다. 이 결정은 후보 구현, 통합, 전달, 실기기 실행이나 교체·배치 보존 결과를 수용하거나 새 효과를 승인하지 않는다.

읽기 전용 소스·해시 확인과 `/usr/bin/gimp --version`(3.2.2)만으로 재감사했으며 Windows, 사용자 데이터, 설치 및 테스트 파일 쓰기는 수행하지 않았다. 지정 Inspector scratch 및 별도 실행 프로세스는 남기지 않았다. Main 소유 `host:.work/gimp-workflow-actions/lead-engineer/reference/`, `host:.work/gimp-basic-actions/lead-engineer/implementation-v1/`의 기준 ZIP/소스 근거, `host:.work/setup-gimp/project-foundation/initial-host/sdk/`의 고정 SDK는 변경하지 않았다. Main이 필요한 증거를 보존하고 해당 비교·빌드·후속 검증의 의존성이 끝난 뒤에만 정리한다.
