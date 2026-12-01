# Phase 02 — 70개 통합판 Plan v4 독립 검토

**Mode:** `plan_review`  
**Disposition:** `REVISION_REQUIRED`

## 대상·권한·연속성

유일한 검토 대상은 `02_plan_v4.md` (SHA-256 `ae1ef5cf7246cfc5c05c7611fe242aad8319d4ca0dd5ef19e38acb059fc8daea`)이다. 승인 범위는 `01_conception_v2.md` (`6d014a9d47724731dc6bcab32ab5263ebbf36af1b2a13bf7dabcb78e4215c246`)와 `_pipeline_state.json`의 사용자 승인 기록이다. 제품 Architecture 기준, 로드맵 및 Coding OpenCode Profile, Manuals 30/60/70을 적용했다. 신규 24개 범위와 정식 경로는 승인됐으나 v4 Plan/Beta 효과는 미승인이다.

직전 `02_plan_review_attempt-003.md`는 SHA-256 `106242f91436e0ce901408e3cd964a9ef357b6556453fe66478bb194d2c7ba88`의 `02_plan_v3.md`에 대한 기술 준비성 판정이다. v4의 재검토 사유는 51→70개의 실질 확대와 그에 따른 수용·실기기 시험 변경이다. v3 및 당시 제한된 Beta 승인, `03_step_audit_WU-001.md`의 51개 대상 비수용은 역사로 보존한다. 상태는 51개 제작·전달 미실행, 70개 후보의 Plan/Beta 미결정을 구분한다. 선행 감사의 두 P1(일반/링크 레이어 가져오기, 지우기 fixture의 선택 안팎 불투명도)은 v4:23–24의 **계획상 관찰 의무**에 반영됐다. 확대판 설계나 실제 결과가 수용된 것은 아니다.

## 요구와 근거 대조

- **정확한 범위·WU:** 승인된 4+7+10+3 항목의 GIMP 액션 ID를 `docs/research/gimp-shortcuts-3.2.2/inventory.csv`(SHA-256 `b20a4f5b0f5260ad8b2acbf34f1ae02b839321a28fe034d0bc5cb460fc195a2f`)에서 대조했다. 24개 모두 서로 다른 `default-key` 미등록 항목이며 키가 있다. 46개 보존과 단일 수동 교체, Studio 분류·D200H 버튼 배치는 하나의 설치·복구 단위다. 별도 51개 ZIP, 상태 읽기, GIMP 설정 변경, 브리지, 자동 배치 및 다이얼은 범위 밖이다. 인벤토리는 문장부호·수정키 등의 Windows/Studio 해석이나 RDP 전달 증거가 아니다.
- **U1/U2 — 패키지와 요청:** Git HEAD가 없는 제품 스냅샷에서 읽기 전용 대조했다. `gimp-editing-catalog/06_delivery.md` 기준 ZIP의 실측 해시 `ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23`, 단일 루트 `com.ulanzi.ulanzigimp.ulanziPlugin`, UUID `com.ulanzi.ulanzistudio.ulanzigimp`, 고유 D200H Keypad 액션 46개와 내부 파일 58개를 확인했다. ZIP의 카탈로그·HTML/JS와 현재 소스, ZIP SDK와 고정 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`의 바이트가 일치한다. `scripts/build-plugin.py:21–67`은 현재 46개·기존 요청 문자열 검사를 하고 `Tooltip`에 키만 넣는다. `plugin/app.js:3–10`, SDK `ulanziApi.js:326–329`, `scripts/test-plugin.mjs:95–153`은 등록·OPEN 조건과 호출/프레임을 관찰할 재사용 기반이다. v4:17–18은 최종 ZIP의 재생성·경로·리소스 및 기존 객체·매핑·런타임 보존, 추가 24개만 허용, 최종 추출본의 독립 기대값과 70개·슬롯·비실행·끊김·복구의 요청 경계를 개발과 Phase 05에 요구한다. 기준 ZIP과 현재 코드는 그 관찰의 입력이지 확대판 결과가 아니다.
- **U3 — 교체 및 다른 실기기 의무:** v4:19,23–26,30–34의 Windows 해시/실제 위치, 재배치 전 원본 슬롯 대조, 불명·차이 시 중단, 일치 시 기존 버튼 양성 결과, Windows 사용자의 제품 폴더 백업·수동 교체·복원은 통합판 경계를 유지한다. 이전 `06_user_feedback.md`는 이전 판의 긍정 보고로만 적용한다. 일반 레이어 추가, 맨 위/아래 단독 선택, 지정 색·패턴의 선택 안팎 대조와 지우기 알파, 도구 활성화 및 실제 GIMP 보기 변화는 양 입력원의 결과를 구별한다. 지우기 무선택 경고를 ZIP과 첫 지우기 전 Studio 양쪽에서 보게 하고, 이미지 복구와 설치 원복을 분리했다. 미실행·실패, 시뮬레이션, 알 수 없는 효과의 재시도는 실기기 성공을 대신하지 않는다. 아래 두 공백은 남는다.

## 차단 발견 — U3

1. **P1 — 다른 문서가 생겼다는 사실만으로 이미지 복제를 통과시킬 수 있다.** v4:23의 조건인 ‘다른 이미지가 만들어지고 원본은 남아야’는 빈 새 이미지나 다른 내용으로 만든 별도 문서도 만족한다. Conception v2:7의 요구는 *현재 이미지 복제*이며, GIMP 3.2.2 `app/actions/image-actions.c:60–64`와 `image-commands.c:222–241`은 현재 활성 이미지에 `gimp_image_duplicate()`를 호출한 뒤 별도 표시를 연다. 각 입력원에서 식별 가능한 폐기용 원본(예: 내용이 다른 이름 붙인 두 레이어)을 쓰고, 독립된 결과가 원본의 식별 가능한 내용과 레이어 구성을 복제하며 원본도 변경 없이 남는지 대조하도록 요구해야 한다. 문서 수나 탭 표시만으로는 닫히지 않는다.
2. **P1 — 보이는 내용 복사의 결과가 이전 입력의 클립인지 구별하지 못하며, 기존 클립보드 미검사만으로는 시험 데이터를 격리하지 못한다.** v4:19,25는 두 입력을 동등한 상태에서 실행하고 합성 결과를 붙여 보지만, 키보드가 만든 정답 클립을 Deck 시험 전에 그대로 두면 Deck 복사가 무반응이어도 같은 결과를 붙일 수 있다. 반대로 붙여 검증하거나 붙여넣기 두 액션을 시험할 때는 기존 사용자 클립이 아닌 시험 데이터가 입력임을 먼저 확립해야 한다(Conception v2:12). GIMP 3.2.2 `app/actions/edit-actions.c:108–119,156–167`은 복사·붙여넣기의 클립보드 효과를 선언하며, `app/core/gimp-edit.c:411–434`, `app/core/gimp.c:1046–1057`, `app/widgets/gimpclipboard.c:649–680`은 보이는 내용 복사가 GIMP 버퍼와 GTK 클립보드를 갱신할 수 있음을 보여준다. Windows로의 클립보드 리디렉션 여부는 이번에 관찰하지 않았다. 후속 Plan은 사용자가 기존 내용을 검사·기록하도록 하지 않으면서, 클립보드가 바뀔 수 있음을 시험 전에 알리고 기존 내용이 필요한 상태에서는 시작하지 않는 경계를 명시해야 한다. 각 복사 시험 직전 기대 합성과 다른 식별 가능한 시험 클립을 넣는 등 무반응과 이전 성공의 재사용을 배제하고, 검증 및 신규 붙여넣기 각각은 해당 시험용 클립만 사용하도록 해야 한다. 단순히 ‘동등한 초기 상태’ 또는 ‘기존 내용은 검사하지 않음’을 반복하는 것으로는 닫히지 않는다.

## 다음 책임과 자원

Main(Lead Engineer)이 Manual30에 따라 두 U3 공백을 후속 Plan에서 보완하고 이 판정 및 대상 바이트를 보존한 채 fresh 검토에 제출한다. 정확한 후속 Plan의 기술 준비성과 사용자 Plan/Beta 결정 전에 확대판 설계·구현 또는 전달을 진행하지 않는다. 이 결정은 Git/배포·설치 권한이나 실제 성공을 판단하지 않는다. 빌드, 설치, 사용자 폴더 접근, Windows/Studio/D200H/RDP 조작 및 전달은 하지 않았다.

Inspector scratch나 잔류 프로세스 없음. 기준 ZIP `.work/gimp-editing-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip`과 GIMP 소스 `.work/gimp-shortcut-inventory/lead-engineer/v1/`는 Main, 고정 SDK `.work/setup-gimp/project-foundation/initial-host/sdk/`는 Foundation 인계 후 Main의 참조 자원이다. Main은 후속 비교·재현에 필요한 근거와 고정 입력을 보존하고 사용 중인 작업이 없음을 확인한 뒤에만 정리를 판단한다.
