# Phase 03 독립 설계 재감사 — gimp-retouch-navigation / WU-01

- Mode: `step_design_audit`, 두 번째 평가. 대상 WU-01(발행 WU-001).
- Subject: `03_step_WU-001.md` (`8b5f1824e3b8446b4a843f8e3da23954593145ad7fa70f0b25d03446f91d3fb6`) 및 `03_validation_contract.md` (`aed602ba2ba8e64c20295be953416e205490af2c471961ef55ceac8517f84c6f`). U3의 ‘창을 이미지에 맞추기’ 행만 `03_validation_contract_WU-001_v2.md` (`aa15622ad750d9135a11cfabd4ba41806beb07703bdd639f25f8d9f9694cbb33`)로 대체한 정확한 조합이다. 해시는 SHA-256이다.
- Basis: 승인 `01_conception.md` v1 및 `02_plan.md` v1 (`5997b7d5be7a274a02224703992d23bb728e19082464b135ac7a0102df103e07`), `02_plan_review.md`의 `READY_FOR_USER_DECISION`, `_pipeline_state.json`의 Plan 승인 및 제한적 Beta RUN, 제품 AGENTS와 제품 기준 → 온톨로지 → 원칙 → 아키텍처 가이드, 활성 Profile 및 Manual40/60. 직접 선행 결정은 `03_step_audit_WU-001.md`의 `STEP_DESIGN_NON_ACCEPTANCE`다. 재감사 계기는 양성 기준을 단순 창 크기 변화에서 두 이미지의 표시 영역 맞춤으로 바꾼 것이다.
- Scope: 설계와 관찰 기준만 판정한다. 새 구현·ZIP 합격, Studio/Windows/RDP/실기기 동작, 전달이나 베타 준비 여부는 판정하지 않는다. 새 효과 권한은 없다.

## 근거와 판단

- **U3 창 맞춤 — 기존 발견의 오탐 경로는 해소.** 제품 인벤토리가 지정한 공식 GIMP 3.2.2 원본 보존 아카이브의 SHA-256 `6c5f8cbabe081f405633a2d32b79a08166aeb7b43c7f548391608dc0d0de71be`를 직접 대조했다. `app/actions/view-actions.c:88–92,151–155,322–327`의 `Ctrl+J`는 `Ctrl+Shift+J` 및 `F11`과 별개다. `app/actions/view-commands.c:1139–1149` → `app/display/gimpdisplayshell-scale.c:868–904`는 활성 셸의 창에 `grow_only=FALSE`로 맞춤을 요청한다. `app/display/gimpimagewindow.c:1582–1691`은 무한 캔버스가 꺼졌을 때 현재 배율로 산출한 이미지 너비·높이를 사용한다. 두 변 모두 장식을 합쳐 작업 영역보다 작고 표시 영역과 다른 상태라면 양쪽 이미지 치수가 선택되며, 상태바 최소 너비에 걸리지 않을 때 기존 비캔버스 영역을 더해 `gtk_window_resize`를 호출한다. `app/display/gimpdisplayshell-callbacks.c:97–102,252–275`의 `disp_width/height`는 실제 캔버스 할당이어서 v2가 외곽 창 높이·너비 대신 선택한 측정 대상이 맞다. ±4px는 같은 스크린샷 좌표에서의 허용오차이지 GIMP가 보장하는 값이 아니다. 측정 가능한 초기 차이, 전후 창 모드와 배율 유지, 두 이미지에서 양쪽 변 각각의 일치와 서로 다른 종착 크기를 요구하므로 전체화면·최대화, 고정 임의 크기, 확대율만 변경, 무반응으로는 기존 양성 기준을 통과할 수 없다. 작업 영역·최소 크기·측정 제약에 걸린 경우를 미확인으로 둔 것도 적절하다. 다만 아래의 배율 후속 경로 때문에 수정된 기준 전체는 아직 수용할 수 없다.
- **나머지 설계와 관찰:** Step 및 기본 계약의 해시가 선행 감사와 동일하며 v2의 대체 범위는 창 맞춤 한 행뿐이다. 0.4.0 보존 ZIP 해시가 승인 Plan과 일치함을 확인했다. 단일 제품 루트, 82개 파일, 70개 매니페스트 액션과 제품 카탈로그·HTML·JS의 기준본 일치도 확인했다. 앱은 등록 UUID의 `run` 및 `OPEN`에서만 요청한다. 인벤토리 해시 역시 선행 감사와 일치한다. 이를 바탕으로 기존 70개와 실제 파일 보존·독립 기대값으로 96개 모의 계측(U1/U2), 신규 키 매핑, 도구·수치·줌·중앙·강제 이력의 일반 이력 대조·검색·레이어 탭의 U3 기준에 관한 선행 직접 관찰을 재사용한다. U3의 정확한 해시/위치 및 재배치 전 슬롯 비교, 기존 무해한 버튼 확인, 폐기용 문서, 동등한 키보드/Deck 시작 상태, 중단·수동 복원·자동 재시도 금지와 실제 관찰 의무도 그대로다. 이전판의 사용자 관찰과 정적 소스는 이번 실기기 결과를 대체하지 않는다.

## 차단 발견

**P1 — U3 창 맞춤 시험에 ‘창 크기에 따라 이미지 확대/축소’ 상태의 사전 판별이 없다.** `03_validation_contract_WU-001_v2.md` 1–3항은 100%에서 시작하고 결과도 100%여야 한다고 정하지만, GIMP의 ‘Zoom image when window size changes’가 꺼졌는지는 시작 조건에서 확인하지 않는다. `app/display/gimpdisplayshell.c:707–726,1254–1266`의 토글은 해당 표시 셸의 `zoom_on_resize`를 설정한다. `app/display/gimpdisplayshell-callbacks.c:137–175`는 이전과 이후 캔버스 양 변이 각각 64보다 크고 이 토글이 켜져 있으면, 일반 창에서도 재할당을 받은 후 새/이전 캔버스 대각선 비율로 줌을 다시 설정한다. 위 `Ctrl+J` 경로는 이 토글을 끄지 않는다. 예를 들어 장식과 작업 영역에 여유가 있고 100%에서 실제 렌더링 치수가 480×360인 이미지에 600×450 캔버스를 사용하면, 정상 창 맞춤으로 480×360이 할당된 뒤 해당 토글이 켜진 상태에서는 소스상 줌에 0.8의 비율이 적용된다. 이때 창의 초기 조건이 비최대화·비전체화면이고 화면 한도를 충족해도 올바른 `Ctrl+J`와 이후 환경 효과가 합쳐져 3항을 만족하지 않는다. 이것은 소스에서 도출한 반례이며 실기기 관찰은 아니다. 재할당 전 100% 화면만 잡는 것도 해결이 아니다.

**보완 및 종료 기준:** 승인 Plan U3의 ‘맞춤 가능한 상태에서 창 크기를 바꾸고 확대율을 유지’하는 판별을 보존한다. 두 이미지와 각 입력원에서 크기 연동 줌이 개입하지 않는 시험 상태를 사전에 확인·기록하고, 창 재할당이 안정된 뒤 표시 영역·렌더링 경계와 배율·창 모드를 함께 판정할 기준이 필요하다. 해당 전제를 확인할 수 없거나 연동 효과가 개입하는 상태를 제품 키 전달 실패나 성공으로 기록하지 않는다. 배율 유지 조건을 삭제하거나 제품이 GIMP 설정을 읽거나 바꾸게 하는 것은 보완이 아니다. 상태가 검증된 폐기용 조건에서 기존 두 이미지/양 축 대조가 성립함을 소스와 계약으로 확인하면 설계 발견을 닫을 수 있다. Windows/RDP/Deck 실행 증거는 여전히 Phase 06에 남는다.

**Disposition: `STEP_DESIGN_NON_ACCEPTANCE`**

다음 책임: `DESIGN_OR_BASIS_RETURN`. Main(Lead Engineer)이 승인 Plan의 관찰 의미와 효과 경계 내에서 U3 창 맞춤 시험 전제와 관찰 시점을 보완하고, 이 결정과 선행 기준을 보존해 후속 독립 설계 감사를 요청한다.

Inspector 실행 파일·스크래치·잔류 프로세스 없음. 참조한 `host:.work/gimp-shortcut-inventory/lead-engineer/v1/gimp-3.2.2.tar.xz`와 `host:.work/gimp-compositing-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.4.0-beta1.zip`은 Main 소유이며 변경하지 않았다. 소스 재현과 기준판 회귀 및 선행 Work 참조 의무가 끝나고 필요한 근거를 보존한 뒤 Main이 정리할 수 있다. 제품/상태 파일을 편집하거나 Windows·장치·사용자 폴더에 접근하지 않았고 설치·전달은 하지 않았다.
