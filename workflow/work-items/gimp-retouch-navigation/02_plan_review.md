# Phase 02 독립 Plan 검토 — gimp-retouch-navigation

- Mode: `plan_review` (첫 평가)
- Subject: `02_plan.md` v1, SHA-256 `5997b7d5be7a274a02224703992d23bb728e19082464b135ac7a0102df103e07`.
- Basis: 승인 `01_conception.md` v1, SHA-256 `0866a47d3f1a6b39aaf2ffc3e53e0ae2ae7dce593a289e683b08cce46dba416f`; 현행 `_pipeline_state.json`, 제품 `AGENTS.md` 및 제품 기준 → 온톨로지 → 원칙 → 아키텍처 가이드, `docs/project/roadmap.md`, 활성 Coding OpenCode Profile 및 Manual30/60. State에 검토 도중 수신한 진행 의사가 별도로 기록됐으나 `plan_approval`과 `beta_selection`은 비어 있다. Plan과 Conception은 평가 중 바뀌지 않았다.
- Scope: Plan의 요구사항·증거 계약·권한 경계 평가. 새 구현, 실제 Studio/Windows/RDP/장치 동작, 설치, 전달 또는 베타 준비 상태에 대한 판정이 아니다.

## 근거와 판단

1. **기존 70개 + 승인 26개(§결정 대상, U1/U2/U3).** 보존 ZIP `Ulanzi_gimp-0.4.0-beta1.zip`의 SHA-256을 직접 대조해 Plan 및 이전 `05_integration.md`/`06_delivery.md`와 일치함을 확인했다. ZIP에는 단일 제품 루트 `com.ulanzi.ulanzigimp.ulanziPlugin`, 플러그인 UUID `com.ulanzi.ulanzistudio.ulanzigimp`, 카탈로그 70행·고유 액션 UUID 70개·내부 파일 82개가 있다. 현재 제품 `catalog/actions.json`의 내용 및 `plugin/app.html`, `plugin/app.js` 바이트가 해당 ZIP과 일치했다. HTML은 묶인 SDK → 액션 맵 → 앱을 로드하고 앱은 등록 UUID의 `run`과 `OPEN`을 조건으로 키를 보낸다. 보존 추출본에 기존 Node 검사도 한 번 실행해 70개 매핑과 비실행/연결 경계 검사가 통과했다. 이는 이전 판의 모의 전송 증거다. 기존 `scripts/check-update.py`와 `scripts/test-plugin.mjs`는 46→70 및 0.4.0 전용 기준이므로 그대로 실행해 70→96을 입증할 수 없다. Plan은 검사 *경로* 재사용과 별개로 해시가 맞는 70개 기준, 기존 행·등록 객체·실제 매핑·리소스·런타임과 지우기 경고 보존, 승인분만 추가, 재생성 내부 파일 대조, 추출본에서 독립 기대값으로 96개 전송 및 연결/복구 경계 계측을 요구한다. 이 계약을 구현하면 단순 개수 일치나 카탈로그와 테스트의 동일 오매핑을 통과 근거로 삼지 않는다. 배치는 정적 UUID 비교로 대체하지 않고 재배치 전 실제 슬롯 기록 및 기존 버튼의 브러시→이동 양성 결과에 묶는다. 단일 ZIP은 설치·비교·복구 단위 하나이므로 WU-01이 일관된다.
2. **선행 전달·권한의 비승계.** `../gimp-compositing-actions/05_integration.md`, `06_delivery.md`, `06_user_feedback.md`, `_pipeline_state.json`을 대조했다. 0.4.0-beta1은 Phase 05 수용 및 승인 범위의 서버 전달이 있었고, 사용자 전반 정상 보고도 그 판에만 적용된다. Windows 해시·위치·전후 슬롯, Studio 지우기 경고 표시, 입력원별 신규 24개 세부 관찰 및 Phase 06 Main 결정은 확인되지 않았다. 현재 Plan은 그 판을 비교 기준으로 쓸 뿐 선행 Work를 닫거나 관찰 누락을 메우지 않는다. 경고 문구 유지에 대한 U1은 Studio 경고 표시의 실기기 검증과 다르다. 선행 RUN 승인도 새 ZIP 작성·전달 권한으로 승계되지 않는다.
3. **새 효과의 판별(U3).** GIMP 3.2.2 `inventory.csv`에서 승인 기능 26개에 해당하는 기본 키 선언을 모두 확인했다. 이는 Studio 전송 문자열/배열 및 `mstsc` 전달의 증거가 아니다. Plan은 동일한 시작 조건에서 물리 키보드와 Deck을 별도로 보고, 결과와 미실행을 나눈다.
   - 12개 도구는 다른 도구에서 목표 도구로 바뀌어야 하며 MyPaint가 없으면 설치하거나 양성으로 기록하지 않는다. `tools-actions.c`의 크기 `{`/`}`, 도구 불투명도 `Ctrl+<`/`Ctrl+>`는 일반 ±1과 다른 `SKIP_PREVIOUS/NEXT`다. U3의 중간값과 전후 수치 기준은 정확한 ±10을 ±1, 기본값 복원, 범위 끝 포화, 다른 속성 변경과 구별한다. 각 시험에서 이 결과들이 겹치지 않는 값과 조절을 지원하는 도구를 쓰는 것은 Step에서 구체화할 일이다.
   - 25%/400%, 50%/200%는 인벤토리의 Shift 유무로 갈리는 쌍이다. 다른 초기 배율과 정확한 도착 배율을 요구한다. 가운데 이동은 치우친 스크롤 위치에서 배율 유지와 중앙 이동을, 창 맞춤은 `view-shrink-wrap` (`Ctrl+J`)의 실제 GIMP 창 크기 변화를 보면서 배율이 그대로임을 확인해 `view-zoom-fit-in` (`Ctrl+Shift+J`)과 구별한다. GIMP 원문 `view-commands.c`와 `gimpimagewindow.c`상 비최대화만으로 크기 변경이 보장되지는 않는다. Step fixture는 현재 배율에서 보이는 영역과 이미지가 다르고 실제로 맞출 여유가 있는 창을 사용해야 한다. `mstsc` 모드 변화나 조건 불충족은 양성이 아니다.
   - GIMP 원문 `app/core/gimpimage-undo.c` 및 `gimpundo.c`에서 강제 undo/redo는 현재 이력 방향에 연속한 약한 항목을 묶어 이동하며, 강한 픽셀 변경을 반드시 함께 되돌리는 동작이 아니다. 약한 항목 하나와 픽셀 변경만 두면 일반 undo/redo와 같을 수 있다. Plan은 이미 각각 일반과 결과가 다른 양성 이력을 필수로 하고, 같으면 불인정하며 세부 순서를 설계에 맡겼다. 예를 들어 구별 가능한 가시성 변경 두 개를 인접하게 배치해, 각 방향에서 일반 1회는 하나만 바꾸고 강제 1회는 둘 다 바꾸며 픽셀 표식은 유지되는 대조가 가능하다. `dialogs-actions.c`의 검색(`slash`/`KP_Divide`)과 레이어 도크(`Ctrl+L`, `gimp-layer-list`)는 각각 닫혀 있던 검색 UI의 입력 가능 상태와 실제 레이어 탭 활성화를 요구하므로 단순 포커스 변화나 다른 팝업을 받아들이지 않는다. 검색 대화상자를 확인하고 명령은 실행하지 않는다.
4. **수동 베타와 종료(§Beta RUN, U3).** 제안은 최종 U1/U2 관찰·통합 후 Main이 지정 서버 사용자 폴더에 신규 이름 ZIP 하나와 해시를 제공하는 것뿐이다. Windows 교체/복원은 사용자만 수행하며 제품 폴더만 백업·교체하고, 해시/대상이 불명확하거나 기존 배치 결과가 다르거나 확인 불가할 때 계속하지 않는다. 폐기용 문서, 기존 제품 폴더 원복과 GIMP 이력 복구의 분리, 예상 밖 효과 중단, 자동 설치·프로필 접근·덮어쓰기·게시·푸시 금지가 범위를 지킨다. Phase 06에서는 사용자 원본 자료와 정확한 ZIP에 대한 Validator 관찰을 Main이 해석한다. ZIP 전달이나 몇 항목의 양성만으로 누락·실패한 필수 U3를 충족했다고 기록하거나 전체 베타 준비로 닫을 수 없다. 이번 검토는 해당 전달 효과를 승인하지 않는다.

## 결정 및 인계

차단 발견 없음. U3의 소스 기반 시작 조건과 독립 대조는 위 의미를 유지해 Phase 03에서 구체화할 사항이며 별도 Plan 변경 조건이 아니다.

**Disposition: `READY_FOR_USER_DECISION`**

다음 책임: Main(Lead Engineer)은 이 검토가 적용된 Plan v1과 한정된 Beta RUN 제안을 사용자 결정에 부치고, 승인과 효과 범위를 별도로 확인·기록한 뒤에만 Phase 03으로 진행한다. 이전 판의 미결 관찰은 선행 Work에 그대로 둔다.

Inspector가 만든 실행 자원이나 실행 중인 프로세스는 없다. 참조한 선행 0.4.0 ZIP/추출본(`host:.work/gimp-compositing-actions/lead-engineer/implementation-v1/`) 및 GIMP 소스 대조본(`host:.work/gimp-shortcut-inventory/lead-engineer/v1/`)은 Main 관리 자원으로 변경하지 않았다. 현 Work의 비교·설계와 선행 미결 의무에 필요한 동안 보존하고, 필요한 근거의 재현·보존 및 참조 의무를 Main이 확인한 뒤에만 정리한다. Windows·장치·사용자 폴더에는 접근하지 않았다.
