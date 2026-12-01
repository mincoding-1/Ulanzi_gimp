# Phase 02 — 70개 통합판 Plan v5 독립 검토

**Mode:** `plan_review`  
**Disposition:** `READY_FOR_USER_DECISION`

## 대상과 권한

유일한 검토 대상은 `02_plan_v5.md` (SHA-256 `1414dc53280271bb3374573e0d463fd719f7845ae4a8de6d6a963b9f98edce2d`)이다. `01_conception_v2.md` (SHA-256 `6d014a9d47724731dc6bcab32ab5263ebbf36af1b2a13bf7dabcb78e4215c246`)와 `_pipeline_state.json`의 사용자 승인 기록에 따라 기존 46개 보존과 신규 24개가 승인 범위다. AGENTS와 제품 기준 문서(Entry → Ontology → Constitution → Architecture Guide), Coding OpenCode Profile 및 Manuals 30/60을 적용했다. v5 Plan과 Beta RUN/OMIT 및 전달 효과는 아직 사용자가 결정하지 않았다. 이 판정은 선행 51개 Plan 승인이나 기술 판정을 전이하지 않는다.

## 직전 판정과 변경

`02_plan_review_attempt-004.md` (SHA-256 `123817fa89bd6dfc1ed693d0c50f93584b95b718990b9b17f6d65aa68b145487`)의 `REVISION_REQUIRED`는 `02_plan_v4.md`에 대한 판정이다. 현재 v4 해시 `ae1ef5cf7246cfc5c05c7611fe242aad8319d4ca0dd5ef19e38acb059fc8daea`가 직전 판정이 기록한 대상 해시와 일치한다. 두 선행 문서는 별도 경로에 남아 있고 이번 검토에서 변경하지 않았으며 재확인 시 해시도 동일했다. v4→v5 직접 diff에서 실질 변경은 U3 복제·클립보드의 관찰과 시험 전 고지다. WU·대상 환경·24개 기능·교체 및 전달 범위는 바뀌지 않았다. 관찰이 이전에 구별하지 못한 실패를 구별하도록 바뀌었으므로 재검토 사유가 성립한다.

## U3 — 직전 두 P1의 종결 근거

1. **이미지 복제:** GIMP 3.2.2 `app/actions/image-commands.c:222–241`의 콜백은 활성 원본을 `gimp_image_duplicate()`한 뒤 결과에 별도 표시를 연다. v5:19,23은 두 입력원마다 식별 가능한 다층 원본에서 시작하고, 별도 결과의 픽셀 표식과 레이어 수·이름·순서 및 원본 내용·구성 보존을 함께 요구한다. 빈 새 문서, 평면화, 원본 변경 또는 새로운 표시만으로는 통과할 수 없다. Conception의 이미지 복제에 맞는 관찰 기준이다.
2. **보이는 내용 복사와 클립보드:** GIMP 3.2.2 `app/actions/edit-actions.c:108–119,156–167`, `app/core/gimp-edit.c:411–434`, `app/core/gimp.c:1046–1057`, `app/widgets/gimpclipboard.c:649–680`을 출시 소스에서 대조했다. 복사는 보이는 내용을 추출해 버퍼를 갱신하며 GTK 클립보드에도 영향이 있을 수 있다. v5:19,25는 키보드와 Deck **각각의** 실행 전에 정답과 다른 시험 클립을 넣고 확인하고, 대상 입력 1회 후 검사 문서에 붙여 활성 레이어 밖의 표식도 확인한다. 따라서 직전 입력의 정답을 재사용한 무동작과 활성 레이어만 복사한 결과는 통과하지 않는다. 두 신규 붙여넣기 역시 사용자 준비 시험 데이터의 식별 가능한 클립/오프셋을 전제로 새 문서와 원래 좌표를 각각 확인한다. v5:34는 덮어쓰기 가능성을 첫 시험 전에 알리고 필요한 기존 내용을 별도 저장할 수 없으면 중단하도록 한다. Main 및 Validator는 실제 사용자 클립보드를 읽거나 되돌리지 않고 제품에도 그런 기능을 추가하지 않는다. RDP 클립보드 리디렉션 여부는 관찰하지 않았다.

## 나머지 요구와 한계

- **범위와 U1/U2:** `docs/research/gimp-shortcuts-3.2.2/inventory.csv` (SHA-256 `b20a4f5b0f5260ad8b2acbf34f1ae02b839321a28fe034d0bc5cb460fc195a2f`)에서 승인된 4+7+10+3 항목이 서로 다른 미등록 `default-key` 24개임을 확인했다. `06_delivery.md`가 가리키는 0.3.0-beta1 기준 ZIP의 실측 해시 `ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23`, 단일 루트와 고유 액션 46개를 확인했다. 제품 Git HEAD가 없는 현재 스냅샷에서 ZIP의 카탈로그 및 `plugin/app.html`, `plugin/app.js`가 작업 소스와 일치했다. `scripts/build-plugin.py:21–67`의 46개 검사·요청 문자열 검사·키 중심 도움말은 확장 및 경고 구현의 출발점이지 완료 증거가 아니다. 변경 없는 v5:17–18은 최종 ZIP 재생성/내용·기존 46개 보존·신규 24개만 허용, 최종 추출 런타임의 독립 기대값과 실행·비실행·연결 경계 관찰을 개발 및 Phase 05에 요구한다. 하나의 제품과 설치·복구 경계를 갖는 단일 WU가 적절하다.
- **나머지 U3와 효과:** v5:19,23–26,30–36은 같은 최종 ZIP, 실제 설치 위치·해시·재배치 전 슬롯 대조와 기존 버튼 양성 결과, 물리 키보드/Deck 각각의 폐기용 문서 결과를 유지한다. 일반 레이어 추가 vs 링크·다른 문서, 지우기 선택 안팎의 초기 불투명도와 경고, 선택/채우기·도구·보기의 실제 결과가 유지된다. 이전 `06_user_feedback.md`는 이전 판의 사용자 보고일 뿐 이번 결과가 아니다. 새 이름 ZIP 하나와 SHA-256 제공이라는 Beta 제안, 사용자 수동 교체·복구, 불명 시 중단, 불명 효과 자동 재시도 금지, 상태 읽기·브리지·설정 변경·자동 설치·게시·푸시 금지가 유지됐다. 시험용 클립 초기화와 고지는 기존 시험 효과를 안전하게 구분하는 조건이지 새 제품 기능이나 Main의 Windows/사용자 데이터 조작 권한이 아니다.

Plan 수준의 차단 발견은 남지 않는다. 이는 기술적 검토 준비성 판정으로 Windows 키 해석, RDP 전달, 구현·설치·수용·출시를 입증하거나 승인하지 않는다. Main(Lead Engineer)은 Manual30에 따라 이 정확한 v5를 사용자에게 제시해 Plan 및 Beta RUN/OMIT와 허용 효과를 결정받는다. 그 전에 Phase 03 또는 전달을 시작하지 않는다.

## 자원

읽기 전용 점검만 수행했다. 빌드·설치·사용자 폴더 접근·Windows/장치 조작·전달 없이, 할당된 Inspector scratch `.work/gimp-compositing-actions/inspector/plan-v5/`와 잔류 프로세스는 없다. 기존 기준 ZIP `.work/gimp-editing-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip`, GIMP 참조 `.work/gimp-shortcut-inventory/lead-engineer/v1/`, 인계된 고정 SDK `.work/setup-gimp/project-foundation/initial-host/sdk/`는 Main 소관으로 그대로 두었다. 비교·재현에 필요한 입력과 근거를 보존하고 사용 중인 작업이 없음을 확인한 후에만 Main이 정리를 판단한다.
