# WU-01 — 편집 카탈로그 업데이트 설계 v1

Main(Lead Engineer) 직접 설계. Target Work Unit: WU-01(발행 표기 WU-001). 근거: 사용자 승인 `02_plan.md` v1, `02_plan_review.md`, `03_validation_contract.md`. 0.2.0 기준 ZIP의 내부 50개 파일과 현재 소스·SDK 재생성이 일치한다는 Plan 검토를 재사용한다. 신규 입력 문자열을 기존 빌더가 허용하지 않으므로 이를 제한적으로 확장한다.

## DS-01 — 하나의 카탈로그

`com.ulanzi.ulanzigimp.ulanziPlugin`, `com.ulanzi.ulanzistudio.ulanzigimp`, 카테고리 `Ulanzi_gimp` 유지. 기존 38개 매니페스트 객체, 카탈로그 행, 자산 및 실행 파일은 그대로 둔다(생성 키 맵은 기존 38개 값을 보존하고 새 값만 추가). 매니페스트 `0.3.0`, 전달 파일 `Ulanzi_gimp-0.3.0-beta1.zip`. 새 8개는 기존 목록 뒤에 붙이며 `분류 · 동작`, 고유 UUID 접미사 및 개별 PNG 아이콘을 사용한다. 기존과 같은 Windows/D200H Keypad, 멀티액션 비활성화. 다이얼이나 자동 배치를 만들지 않는다.

| UUID 접미사 | 카테고리 · 표시명 | GIMP 기대 입력 | Studio 요청 후보 |
|---|---|---|---|
| `brush-size-decrease` | 브러시 · 크기 줄이기 | `[` | `[` |
| `brush-size-increase` | 브러시 · 크기 늘리기 | `]` | `]` |
| `brush-opacity-decrease` | 브러시 · 도구 불투명도 낮추기 | `<` | `Shift+,` |
| `brush-opacity-increase` | 브러시 · 도구 불투명도 높이기 | `>` | `Shift+.` |
| `layer-select-above` | 레이어 · 위 레이어 선택 | `Page Up` | `PgUp` |
| `layer-select-below` | 레이어 · 아래 레이어 선택 | `Page Down` | `PgDown` |
| `brush-size-reset` | 브러시 · 크기 기본값 복원 | `\` | `\` |
| `toggle-selection-outline` | 보기 · 선택 영역 테두리 표시 전환 | `Ctrl+T` | `Ctrl+T` |

GIMP 의미와 키는 GIMP 3.2.2 [`tools-actions.c`](https://github.com/GNOME/gimp/blob/GIMP_3_2_2/app/actions/tools-actions.c), [`layers-actions.c`](https://github.com/GNOME/gimp/blob/GIMP_3_2_2/app/actions/layers-actions.c), [`view-actions.c`](https://github.com/GNOME/gimp/blob/GIMP_3_2_2/app/actions/view-actions.c)에서 확인했다. 공식 SDK가 문자열을 전달하고 수정키 조합 예를 제공하나 Studio의 신규 키 이름을 명세하지는 않는다. `Shift+,`/`Shift+.`는 미국 배열의 `<`/`>`에 대응한다. `PgUp`/`PgDown`은 [Qt의 이식용 키 시퀀스 예시](https://doc.qt.io/qt-6/qkeysequence.html)에 따른 후보일 뿐 Studio가 같은 파서를 사용한다는 근거는 아니다. 나머지 기호도 키 이름 지원을 주장하지 않는다. 사용자의 배열에서 키보드 기준과 실제 효과를 비교한다. 실패하면 영향과 참조 표기를 기록하고, 동일 기본 동작을 내는 **단일 대체 입력**만 후보로 평가한다. 동시에 두 키 표기를 보내거나 자동 재시도하지 않는다.

## DS-02 — 빌드·실행·교체 경계

기존 Python 빌더와 고정 common-html 커밋 `79de0b0b087546e684afd23f97223f7a7bc392da`를 사용한다. 46개 검사에 `브러시` 분류와 표의 신규 문자열만 추가 허용한다. HTML 및 `onRun`에서 등록 UUID·OPEN 상태만 확인하여 한 번 요청하는 루틴은 변경하지 않는다. SDK·설치 폴더·기존 액션을 보존하는 0.2.0 기준본 대조를 별도 실행한다. 검사 도구를 갱신하되 선행 Work의 보존된 소스·도구·ZIP은 그대로 둔다.

사용자는 Studio 완전 종료, 기존 제품 폴더 탐색 경로 밖 백업, 신규 동일 폴더 복사, 재배치 전 슬롯 비교 순으로 확인한다. 해시·설치 위치 불명이나 슬롯 변경 시 작업을 멈춘다. 변경된 슬롯을 누르거나 재배치하지 않는다. 예기치 않은 효과라면 반복하지 않고, 필요한 경우 Studio 완전 종료 후 이전 폴더만 복원한다. Windows 설치/시험은 사용자만 한다. 데이터나 프로필을 직접 편집하는 기능은 없다.
