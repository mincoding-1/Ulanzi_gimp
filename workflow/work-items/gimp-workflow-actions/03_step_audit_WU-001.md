# WU-001 — Phase 03 설계 감사

- Mode: `step_design_audit`. WU-01(WU-001)의 첫 독립 설계 감사.
- Subject: `03_step_WU-001.md` v1 (`dcbb877d6df4d1dcf10d2942592e58fc1f444f9e816a9721444c6068d131c9d4`), `03_validation_contract.md` v1 (`ab1e873b0c1224709f8d8bcdd2515dcd2c478601eff00e11f48d4f091ce7edfd`); 괄호 안은 SHA-256.
- Basis: `01_conception.md` v1, `02_plan.md` v1 (SHA-256 `048f58cae21624b09988c17d3f91b7c7816e96431986b9f6010a4747067cdc7e`), 해당 바이트의 `02_plan_review.md` 및 `_pipeline_state.json`에 기록된 사용자 Plan/Beta RUN 승인. 제품 AGENTS/Architecture 기준, 활성 Profile 및 Manuals 40/60 적용.
- Source and baseline: 호스트 `/home/ubuntu/dev/Ulanzi_Plugins/gimp`, 제품 `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`. 제품은 아직 HEAD가 없는 작업 트리다. 선행 `gimp-basic-actions/05_request.md`가 지목한 호스트 보존본 `host:.work/gimp-basic-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.1.0-beta1.zip`의 SHA-256은 `06_delivery.md` 및 Plan의 `094432e797bba9bcb3435e6234716733cb5b550276e35349db8b067df649425b`와 일치했다. 현재 `scripts/build-plugin.py`의 `files()`와 고정 SDK 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`에서 읽은 45개 내부 경로·파일 내용을 메모리에서 생성하여 ZIP과 전부 일치함을 확인했다. 현재 `scripts/test-plugin.mjs`의 SHA-256은 `2bcb5d5be3ed1d439fa22bb372c6d032bf846951250585f2db98e2c05f76b826`이다. 이 결과는 기준의 적용 가능성을 뒷받침하며 38개 후보의 빌드/동작 관찰은 아니다.

## 요구별 평가

- **U1 / DS-01·02 — 식별자, 통합 패키지:** 원본은 단일 설치 루트 `com.ulanzi.ulanzigimp.ulanziPlugin`, 플러그인 UUID `com.ulanzi.ulanzistudio.ulanzigimp`, 고유 액션 UUID 33개, 전 항목 D200H/Keypad 및 멀티 액션 비활성화다. 매니페스트 이름·리소스 참조·카탈로그 행을 실제 원본에서 확인했다. 현재 빌더는 카탈로그에서 동일한 규칙으로 이름, UUID, 키 맵, 아이콘 경로를 만들며 33개 및 그룹 제한을 둔다. 이를 확대하면서 기존 객체·행·리소스를 유지하고 5개만 덧붙이는 설계는 가능하다. `check-zip.py`의 별도 파일, 내부 경로·내용 동등성 및 안전 추출 검사와 새 beta1 의미 비교는 서로 다른 실패를 가려낸다. 전자는 재생성과 전달 후보의 불일치를, 후자는 재현 가능하지만 기존 계약을 깨는 변경을 찾는다. 후보 38개의 실제 무결성·등록은 아직 미검증이다.
- **신규 5개 / U2 — 바인딩과 런타임:** Main 보존 GIMP 3.2.2 참조의 `context-actions.c:46–56`, `quick-mask-actions.c:50–55`, `file-actions.c:142–146,174–178`에서 `D`, `X`, `<shift>Q`, `<primary><shift>S`, `<primary><shift>E`와 각 액션 의미를 대조했다. 신규 접미사와 요청 문자열은 기존 33개와 충돌하지 않고 현재 빌더의 형식에 맞는다. `plugin/app.js`와 고정 `ulanziApi.js`의 `onRun()`/`hotkey()`를 대조하면 등록 UUID·OPEN 조건과 `keylist` 전송을 데이터 추가만으로 재사용할 수 있다. 현재 모의 Studio는 추출본과 포함 SDK를 실제 실행해 독립 기대값으로 호출과 프레임을 검사한다. 이를 38개로 확장하고 선행 `03_validation_contract_WU-001_v2.md` C2의 비실행·미등록·연결 불가·복구 무재전송 조건을 유지하는 설계는 적절하다. Windows 키 해석이나 GIMP에서 발동한 동작을 이 검사로 대신할 수 없다.
- **U3 — 수동 교체 및 실기기:** Plan/DS-02는 Studio 완전 종료, 기존 제품 폴더만 탐색 경로 밖 백업, 동일 위치 수동 교체 및 문제 시 중단·기록과 원복을 유지한다. 프로필/실험 플러그인 편집 및 자동 재시도는 금지된다. 검증 계약의 교체 전후 슬롯–액션 비교는 재배치로 소실을 가릴 수 없고 기존의 무해한 버튼 실행을 별도로 요구한다. 식별된 ZIP과 환경에서 실제 배치 슬롯만 주장하고, 선행 33개 정상 사용자 보고를 새 설치의 증거로 전이하지 않는다. 빠른 마스크의 켜짐/꺼짐 관찰 및 사용자 원본 보고와 전달 ZIP을 대조하는 Validator 역할도 적절하다. 단, 네 신규 액션의 초기 상태가 아래와 같이 다른 동작의 성공을 허용한다.

## P1 — U3의 양성 관찰이 일부 다른 동작을 구별하지 못함 (`DESIGN_OR_BASIS_RETURN`)

`03_validation_contract.md:11–15`는 Plan U3와 Conception의 개별 신규 동작을 입증하기에 충분히 구별되는 초기 상태를 정하지 않았다.

- 저장·내보내기 행은 대화상자가 닫힌 폐기용 이미지만 요구해 저장/내보내기 이력이 없는 신규 이미지를 허용한다. GIMP 3.2.2 [`file-commands.c`](https://raw.githubusercontent.com/GNOME/gimp/GIMP_3_2_2/app/actions/file-commands.c)의 `file_save_cmd_callback`에서 파일이 없는 `GIMP_SAVE_MODE_SAVE`는 `SAVE_AS`의 동일 `file_save_dialog_show(… "Save Image" …)`로 떨어지며, 내보낸 대상이 없는 `GIMP_SAVE_MODE_EXPORT`는 `EXPORT_AS`와 같은 `file_export_dialog_show`를 호출한다. 현재 `docs/beta-test.md:28–29`의 기존 버튼 시험도 이 결과를 전제로 한다. 따라서 가령 실제 경로에서 Deck의 Shift가 누락되어 `Ctrl+S`/`Ctrl+E`가 발동해도 올바른 물리 키보드 입력과 같은 대화상자가 보여 U3를 잘못 통과할 수 있다. U2는 그 하류의 차이를 관찰하지 않는다.
- 색상 두 행 모두 전경 흰색·배경 검정으로 시작할 수 있다. 그 상태에서는 교환과 기본색 복원이 모두 전경 검정·배경 흰색을 만들므로, 실제 GIMP에서 서로 다른 바인딩이 사용되어도 동일한 양성 결과로 기록될 수 있다.

**필요한 결과 및 닫힘 증거:** Main은 successor 검증 기준에서 키보드와 Deck 각각의 동등한 초기 상태 및 관찰이 위 대체 동작을 배제하도록 정한다. 예를 들어 색상에는 서로 다른 비흑백 색상의 쌍을 쓰고, 파일에는 기존 XCF/내보내기 대상이 지정된 격리된 폐기용 테스트 상태 또는 같은 구별력을 가진 안전한 방법을 사용한다. 기존 대상 사용 시 오입력이 직접 저장/재내보내기를 일으켜도 실제 작업물에 닿지 않게 하며, 정상 경로는 대화상자 확인·취소까지만 수행한다. 단순히 같은 대화상자를 두 번 보거나 제목을 다시 적는 것은 닫힘이 아니다. 수정 기준에서 정상·대체 경로의 기대 관찰이 구별됨을 다음 독립 설계 감사에 제시하고, 실제 입력 및 결과는 예정된 Phase 06에서 확인한다.

## 결정

**Disposition: `STEP_DESIGN_NON_ACCEPTANCE`.** 다음 책임은 Main(Lead Engineer)에게 있다. 승인된 Plan 및 효과 범위 안에서 U3 검증 기준의 후속본을 만들고 이 결정과 원본을 보존하여 새로운 독립 설계 감사를 요청한다. 이번 결정은 구현, 전달, Windows 교체 또는 실기기 결과에 대한 판정이 아니다.

읽기 전용 검사만 수행했으며 사용자 폴더·Windows에 접근하지 않았고 Inspector scratch나 실행 프로세스를 남기지 않았다. Main 소유의 beta1 보존본과 GIMP 참조(`host:.work/gimp-workflow-actions/lead-engineer/reference/`)는 변경하지 않았다. 필요한 비교·매핑 근거를 보존하고 후속 검토·검증의 이용이 끝나기 전에는 정리하지 않는다. 고정 SDK 참조 역시 후속 빌드·검증 의존성으로 남는다.
