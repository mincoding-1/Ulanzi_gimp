# Phase 03 독립 설계 감사 — gimp-retouch-navigation / WU-01

- Mode: `step_design_audit`, 최초 평가.
- Subject: `03_step_WU-001.md` SHA-256 `8b5f1824e3b8446b4a843f8e3da23954593145ad7fa70f0b25d03446f91d3fb6`, `03_validation_contract.md` SHA-256 `aed602ba2ba8e64c20295be953416e205490af2c471961ef55ceac8517f84c6f`.
- Basis: `01_conception.md` v1, `02_plan.md` v1 SHA-256 `5997b7d5be7a274a02224703992d23bb728e19082464b135ac7a0102df103e07`, `02_plan_review.md`의 `READY_FOR_USER_DECISION`, 현행 `_pipeline_state.json`의 사용자 Plan 승인과 제한된 Beta RUN 선택. 제품 `AGENTS.md`, 제품 기준 → 온톨로지 → 제품 원칙 → 아키텍처 가이드, 활성 Coding OpenCode Profile 및 Manual40/60 적용.
- Scope: 신규 26개의 설계, 기존 70개 보존 및 U1–U3 관찰 기준. 후보 구현·ZIP, Studio 키 문자열 해석, RDP/실기기 결과, 전달 및 베타 준비 여부의 판정이 아니다.

## 대조 결과

- **DS-01 / 26개 기본 키:** 보존 인벤토리와 제품 CSV의 SHA-256 `b20a4f5b0f5260ad8b2acbf34f1ae02b839321a28fe034d0bc5cb460fc195a2f`가 일치했다. Step의 26행을 GIMP 액션 ID 및 GTK 기본 키와 각각 대조했다. 도구 12개의 키가 일치한다(흐리게·선명하게는 `tools-convolve`, 가위는 `tools-iscissors`, 확대 도구는 `tools-zoom`). 크기 `braceleft/braceright`와 불투명도 `<primary>less/greater`는 `tools-actions.c`에서 ±1이 아닌 `*-skip`에 해당한다. 보기 6개, `edit-strong-undo/redo`, `dialogs-action-search`, `dialogs-layers`도 기본 선언과 일치한다. `KP_2`, `KP_3`, `KP_Divide` 등은 기본 대체 키일 뿐 동시 전송 대상이 아니다. `{}`와 `Ctrl+<>`에 대한 미국 배열 조합 및 `/`의 Studio 표기는 전송 후보이며 Windows/RDP 호환의 증거가 아니다.
- **DS-02 / U1·U2:** Plan 해시와 일치하는 보존 `Ulanzi_gimp-0.4.0-beta1.zip`을 직접 읽었다. 단일 루트 `com.ulanzi.ulanzigimp.ulanziPlugin`, 플러그인 UUID `com.ulanzi.ulanzistudio.ulanzigimp`, 82개 파일, 70개 고유 액션을 확인했다. 기존 카탈로그와 HTML/앱 런타임은 ZIP과 현행 소스가 일치했다. 26개 접미사는 서로 및 기존 70개와 겹치지 않아 기존 ID 방식으로 총 96개가 된다. 설계의 보존 대상은 기존 경고, 등록 객체, 실제 매핑, 리소스와 런타임까지 포함한다. 해시가 맞는 기준판과의 비교, 지정 스냅샷·고정 SDK에서 재생성한 ZIP의 내부 경로/바이트 대조, 독립 기대값으로 후보 추출본을 계측하는 조합이 적합하다. 기존 `check-update.py` 및 `test-plugin.mjs`는 아직 이전 버전·기대값을 고정하므로 현재 설계에서 가리킨 검사 경로이며 96개를 검증한 실행 결과가 아니다. 구현에서 기존 70개 독립 기대값을 이어 쓰고 Step의 신규 26개를 별도 전사하는 것이 계약과 일치한다. 실제 앱은 등록 UUID의 `run`과 WebSocket `OPEN`일 때만 SDK를 호출한다. U2는 SDK 호출·프레임 계측으로 중복 슬롯, 미등록/외부 UUID, 비실행, 연결 전·종료 후 무전송, 복구 시 과거 입력 미재생과 새 입력 1회를 구별한다. 이 모의 계측을 장치 전달로 승격하지 않는다.
- **U3 / 강제 이력, 조절 및 탐색:** 제품 인벤토리의 공식 원본 해시와 일치하는 보존 `gimp-3.2.2.tar.xz`에서 `app/core/gimpimage-undo.c`, `app/core/gimpundo.c`, `app/widgets/gimpitemtreeview.c`를 읽었다. 강제 undo/redo는 해당 스택에서 연속한 약한 이력을 통과하고 가시성은 약한 이력이다. 보통 눈 클릭의 이력 압축은 직전 가시성 변경의 대상이 같은 항목일 때만 적용된다. 별도 레이어 A와 B를 숨기므로 일반 undo 1회는 B만, 일반 redo 1회는 A만 바꾼다. 강제 1회는 각각 둘 다 바꾸고 선행 픽셀 표식을 보존해야 한다. 독립적 이력 재구성과 일반 대조를 요구하므로 단일 약한 항목에서 일반 취소를 강제 취소로 오인하지 않는다. 도구 12개는 다른 도구에서 시작하며 MyPaint 미가용 시 미확인이다. 조절은 지원 브러시에서 50→40/60으로 ±1·끝값·다른 속성을 구별한다. `slash`는 명령 검색 UI를 열고 입력 확인만 하며 실행하지 않는다. `Ctrl+L`은 단순 포커스 변경이 아니라 `gimp-layer-list` 표시·활성화로 판정한다.
- **U3 / 배율 및 중앙:** `view-actions.c`의 25%/400%와 50%/200%는 각각 Shift 유무로 다른 액션이다. 100%에서 각각 정확한 도착 배율을 보는 기준이 오전송·무변화를 구별한다. `view-commands.c`의 중앙 이동은 양 축 스크롤을 조정한다. 치우친 초기 상태에서 배율과 창 크기가 유지된 채 중앙에 오는 것을 보므로 줌 및 창 조작과 구별한다. 창 맞춤의 키와 구현 경로도 맞으나 아래 양성 기준 갭이 남는다.
- **안전·효과 경계:** 정확한 ZIP 해시/설치 위치와 교체 전후 슬롯을 재배치 전에 확인하고, 원래 배치가 그대로일 때만 폐기용 문서에서 무해한 기존 버튼의 양성 결과를 본다. 교체·복원은 사용자 수동이며 Studio를 트레이까지 종료하고 제품 폴더만 대상으로 한다. 예상 밖 효과/불명 시 멈추고 자동 재시도하지 않는다. 플러그인 폴더 원복이 GIMP 이력 복원은 아니다. 이전 0.4.0 판 사용자 보고는 이번 판 및 이전에 미기재된 개별 효과를 입증하지 않는다. U1/U2의 Phase 05 최종 관찰과 Main 통합 결정 뒤 승인된 ZIP 하나와 해시를 전달하며 U3 사용자 원본 자료를 Validator가 관찰한다. Windows 직접 조작·사용자 프로필 변경·자동 설치·덮어쓰기·게시·푸시는 범위 밖이다.

## 차단 발견

**P1 — U3 창 맞춤의 양성 판정은 이미지에 맞췄는지를 관찰하지 않는다.** `03_validation_contract.md` 16행은 이미지에 맞출 수 있는 초기 상태를 마련하지만, 결과는 ‘실제 GIMP 창 크기가 변하고 확대율 수치는 유지’만 요구한다. 이 기준은 Plan U3의 기존 `Ctrl+Shift+J` 확대율 맞춤과는 구별하지만, Conception 9·12행 및 Plan의 신규 동작인 `Ctrl+J` **창을 이미지에 맞추기** 자체와는 충분히 결부되지 않는다. 예를 들어 기존 GIMP 전체화면 전환도 비최대화 창에서 실제 GIMP 창 크기를 바꾸면서 배율을 유지할 수 있다. 원문 `app/actions/view-commands.c`에서 `view_zoom_fit_in_cmd_callback`은 스케일을, `view_shrink_wrap_cmd_callback`은 창 맞춤 경로를 호출한다. `app/display/gimpimagewindow.c:gimp_image_window_shrink_wrap`은 현재 배율의 이미지 또는 경계 상자 크기와 뷰포트 차이를 기준으로 창 테두리/작업 영역 제약을 반영해 크기를 정한다. U2에서 `Ctrl+J` 프레임을 봤다는 사실은 U3의 실제 동작을 대신하지 못한다.

**보완 및 종료 기준:** 같은 배율에서 맞춤 여유가 있는 폐기용 조건을 유지하고, 키보드와 Deck 각각에서 창의 표시 영역이 시작 크기에서 **현재 배율의 이미지에 맞는 방향과 결과**로 변하는 것을 양성 기준에 묶는다. 전체화면/최대화·RDP 모드 전환이나 이미지와 무관한 크기 변화는 양성이 아니다. 예를 들어 이미지보다 여유가 큰 일반 창이 이미지에 맞춰 줄어들도록 초기 조건과 전후 관찰을 고정할 수 있다. 장식·도크·상태 표시줄의 제약 때문에 바깥 창과 이미지의 픽셀 단위 동일성은 요구하지 않는다. 기준에 기대 결과와 불인정 결과가 구별되면 설계 발견을 닫을 수 있으며, 실행의 실증은 이후 U3에 남긴다. 키 문자열이나 승인 Plan 범위를 바꾸는 보완이 아니다.

**Disposition: `STEP_DESIGN_NON_ACCEPTANCE`**

다음 책임: `DESIGN_OR_BASIS_RETURN`. Main(Lead Engineer)이 승인된 Plan 범위에서 U3 창 맞춤 계약의 후속본을 작성하고 이 결정과 기존 정확한 대상/근거를 보존해 새 독립 설계 감사를 요청한다.

Inspector 실행 자원·잔류 프로세스 없음. 참조 자원 `host:.work/gimp-shortcut-inventory/lead-engineer/v1/`(CSV·원본·조회 소스), `host:.work/gimp-compositing-actions/lead-engineer/implementation-v1/`(기준 ZIP 등)는 변경하지 않았다. Main이 소유하고, 현 Work의 소스 대조·70개 회귀 검사 및 선행 Work의 참조 의무가 끝나고 필요한 근거를 보존한 뒤 정리한다. 이 감사에서 Windows·장치·사용자 폴더·전달 경로에는 접근하지 않았다.
