# WU-01 — 119개 통합판 설계

Main 직접 설계. Target Work Unit: WU-01(발행 WU-001). 승인 `02_plan_v2.md`와 `02_plan_review_attempt-002.md`, `03_validation_contract.md` 적용. 기준 `0.5.0-beta1`은 Plan에 식별한 ZIP에 한정한다.

## DS-01 — 설치 및 등록

`com.ulanzi.ulanzigimp.ulanziPlugin` 폴더, UUID `com.ulanzi.ulanzistudio.ulanzigimp`, `Ulanzi_gimp` 카테고리와 D200H Keypad·멀티액션 비활성을 유지한다. 기존 96개 객체·카탈로그 행·키·도움말·PNG·SDK·HTML/JS를 변경하지 않는다. 매니페스트 `0.6.0`, 전달 후보 `Ulanzi_gimp-0.6.0-beta1.zip`. 다음 23개만 뒤에 붙인다. 분류 접두어와 개별 PNG에 대응 키를 읽을 수 있게 표시한다. 고정 확대율 아이콘에는 키와 배율을 함께 넣는다.

| UUID 접미사 | 분류 · 이름 | GIMP 키 및 Studio 요청 후보 |
|---|---|---|
| `open-toolbox` | 패널 · 도구 상자 열기 | `Ctrl+B` |
| `open-brushes-panel` | 패널 · 브러시 패널 열기 | `Ctrl+Shift+B` |
| `open-gradients-panel` | 패널 · 그라디언트 패널 열기 | `Ctrl+G` |
| `open-patterns-panel` | 패널 · 패턴 패널 열기 | `Ctrl+Shift+P` |
| `zoom-6-25` | 보기 · 6.25% 보기 | `Shift+5` |
| `zoom-12-5` | 보기 · 12.5% 보기 | `Shift+4` |
| `zoom-800` | 보기 · 800% 보기 | `4` |
| `zoom-1600` | 보기 · 1600% 보기 | `5` |
| `revert-zoom` | 보기 · 이전 확대율 복원 | 백틱 (`grave`, 요청 문자는 U+0060) |
| `reset-view-orientation` | 보기 · 보기 뒤집기·회전 초기화 | `!` → `Shift+1` |
| `offset-filter` | 필터 · 오프셋 설정 열기 | `Ctrl+Shift+O` |
| `reshow-last-filter` | 필터 · 마지막 필터 설정 다시 열기 | `Ctrl+Shift+F` |
| `repeat-last-filter` | 필터 · 마지막 필터 즉시 반복 | `Ctrl+F` |
| `image-properties` | 파일 · 이미지 속성 | `Alt+Enter` |
| `open-as-link-layer` | 파일 · 링크 레이어로 열기 | `Ctrl+Alt+Shift+O` |
| `merge-visible-layers` | 레이어 · 보이는 레이어 합치기 설정 열기 | `Ctrl+M` |
| `selection-from-path` | 선택 · 패스에서 선택 | `Shift+V` |
| `last-tool` | 도구 · 이전 도구로 전환 | `Shift+X` |
| `previous-swatch-color` | 색상 · 이전 견본을 전경색으로 | `9` |
| `next-swatch-color` | 색상 · 다음 견본을 전경색으로 | `0` |
| `cut-and-float` | 선택 · 선택 영역 잘라내어 띄우기 | `Ctrl+Shift+L` |
| `anchor-floating` | 레이어 · 떠 있는 레이어·마스크 고정 | `Ctrl+H` |
| `show-in-file-manager` | 파일 · 원격 파일 관리자에서 보기 | `Ctrl+Alt+F` |

GIMP 3.2.2 인벤토리와 공식 액션·명령 소스를 기본 키 및 의미의 근거로 쓴다. 기호, `Alt+Enter` 및 세 수정키 조합은 SDK 요청 문자열 후보이며 Windows/Studio/RDP가 해석했다는 뜻이 아니다. 키보드 배열을 기록하고 별도 양성 시험으로 판별한다. 텍스트 편집의 `Ctrl+B`와는 캔버스 포커스로 구분한다. 대체 키를 함께 보내거나 효과 불명 시 재시도하지 않는다.

## DS-02 — 효과와 주의

기존 런타임의 등록 `run`·OPEN 조건과 한 요청만 유지한다. 포커스·창·선택·프로필·파일 상태를 읽거나 GIMP 설정을 변경하지 않는다. `repeat-last-filter`, `cut-and-float`, `anchor-floating`에만 새 주의 툴팁을 추가한다. 각각 **마지막 설정으로 즉시 필터 적용**, **선택 픽셀을 잘라내어 띄움**, **떠 있는 내용을 연결된 대상에 즉시 합침**을 한국어와 해당 키로 알린다. 기존 지우기 경고는 그대로다. 첫 시험 전 안내에서도 세 편집 효과와 병합은 사용자의 확인 이후라는 점, 링크 파일 의존성, 원격 파일 관리자 위치 효과를 명시한다. 폐기용 문서와 파일만 사용하고 예상 밖 효과면 추가 실행·재배치·신규 시험을 모두 중단한다. 실행 취소/문서 재시작과 플러그인 폴더 원복을 구분한다.

## DS-03 — 재현·교체

Python 빌더는 119개 및 신규 패널·필터 분류, 승인된 키 표현만 허용하도록 확장한다. 고정 common-html 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`를 유지한다. 제품 테스트는 독립 기대값으로 전송을 검증하며, 기존 버전 대비 ID·자산·런타임 비교를 별도 수행한다. 전달 ZIP 하나는 기존 파일을 덮지 않는다. Windows 사용자가 해시·폴더를 확인하고 Studio를 완전히 종료한 다음 기존 제품 폴더만 Plugins 밖에 백업하며, 대상이 비어 있음을 확인한 뒤 교체한다. 불명이나 잔존 시 병합/덮어쓰지 않는다. 슬롯 일치와 기존 버튼의 명확한 양성 결과가 모두 필요하다. 복구는 Studio 종료 후 새 폴더를 밖으로 이동하고 식별된 백업만 복귀하며, 백업이나 대상이 불명확하면 파일을 옮기지 않는다.
