# WU-01 — 70개 통합판 설계

Target Work Unit: WU-01(발행 표기 WU-001). Main 직접 설계. 승인 `02_plan_v5.md`, `02_plan_review_attempt-005.md`, 후속 `03_validation_contract_WU-001_v2.md` 적용. `03_step_WU-001.md` 및 `03_step_audit_WU-001.md`는 51개 선행 범위로 보존한다. 현재 제품은 46개 카탈로그와 고정 SDK를 포함한 패키지, WebView, 빌더 및 검사로 구성된다.

## DS-01 — 유지 및 추가

설치 폴더 `com.ulanzi.ulanzigimp.ulanziPlugin`, UUID `com.ulanzi.ulanzistudio.ulanzigimp`, 카테고리 `Ulanzi_gimp`, D200H/Keypad와 멀티 액션 비활성 유지. `0.4.0` 매니페스트, `Ulanzi_gimp-0.4.0-beta1.zip` 하나. 기존 46개 행·등록 객체·매핑·자산 유지, 아래 목록만 뒤에 추가한다. 분류는 이미 있는 도구·선택·편집·보기·파일·레이어를 쓰며, 이미지는 개별 PNG로 제공한다. 한국어 표시명에는 기존 방식대로 분류 접두어를 붙인다.

| UUID 접미사 | 분류 · 이름 | GIMP 기본 및 Studio 요청 후보 |
|---|---|---|
| `open-as-layers` | 파일 · 레이어로 열기 | `Ctrl+Alt+O` |
| `duplicate-image` | 파일 · 이미지 복제 | `Ctrl+D` |
| `layer-select-top` | 레이어 · 맨 위 레이어 선택 | `Home` |
| `layer-select-bottom` | 레이어 · 맨 아래 레이어 선택 | `End` |
| `fill-foreground` | 편집 · 전경색으로 채우기 | `Ctrl+,` |
| `fill-background` | 편집 · 배경색으로 채우기 | `Ctrl+.` |
| `fill-pattern` | 편집 · 패턴으로 채우기 | `Ctrl+;` |
| `clear-selected-pixels` | 편집 · 선택 픽셀 지우기 | `Delete` |
| `copy-visible` | 편집 · 보이는 내용 복사 | `Ctrl+Shift+C` |
| `paste-as-new-image` | 편집 · 새 이미지로 붙여넣기 | `Ctrl+Shift+V` |
| `paste-in-place` | 편집 · 제자리에 붙여넣기 | `Ctrl+Alt+V` |
| `paths` | 도구 · 패스 | `B` |
| `select-by-color` | 선택 · 색상으로 선택 | `Shift+O` |
| `clone` | 도구 · 복제 도장 | `C` |
| `heal` | 도구 · 복원 | `H` |
| `flip` | 도구 · 뒤집기 | `Shift+F` |
| `align` | 도구 · 정렬 | `Q` |
| `perspective` | 도구 · 원근 | `Shift+P` |
| `unified-transform` | 도구 · 통합 변형 | `Shift+T` |
| `measure` | 도구 · 측정 | `Shift+M` |
| `warp` | 도구 · 워프 변형 | `W` |
| `toggle-guides` | 보기 · 안내선 표시 전환 | `Ctrl+Shift+T` |
| `toggle-rulers` | 보기 · 눈금자 표시 전환 | `Ctrl+Shift+R` |
| `toggle-fullscreen` | 보기 · 전체 화면 전환 | `F11` |

기본 키의 근거는 `product:docs/research/gimp-shortcuts-3.2.2/inventory.csv`의 GIMP 3.2.2 항목이다. 패스의 소스 `b`는 수정키 없는 물리 `B`를 뜻한다. 단일 수정키 조합 형식은 공식 SDK 문서, 복수 수정키는 기존 카탈로그의 표기 방식을 따른다. `Ctrl+Alt`, `Ctrl+기호`, `Delete`, `Home`/`End`, `F11`의 새 Studio 문자열은 Windows/RDP에서의 동작을 입증한 것이 아니며 대상 환경에서 확인한다. 대체 키를 한꺼번에 보내거나 실패를 자동 재시도하지 않는다.

## DS-02 — 전송과 사용자 안전

`plugin/app.html` 및 `plugin/app.js`는 변경하지 않는다. 등록 UUID의 `run`과 OPEN 연결에서만 해당하는 키 요청 한 번. 다른 액션·배치·표시 이벤트·연결 부재는 실행하지 않으며 복구 후 과거 실행을 보내지 않는다. 포커스, 선택, 레이어와 클립보드의 내용은 읽거나 변경 권한을 직접 얻지 않는다. GIMP에서의 효과는 사용자가 포커스를 둔 상황의 원래 동작이다.

새 지우기의 매니페스트 `Tooltip`은 `Delete · 선택이 없으면 활성 레이어나 마스크 전체의 픽셀이 지워질 수 있습니다.`로 고정한다. 기존 46개 툴팁은 유지한다. U1에서는 해당 항목의 정확한 문구를 비교하고, U3 첫 지우기 전에 Studio에 경고 전체가 보이는지 확인한다. 보이지 않거나 잘리면 지우기를 실험하지 않는다. 채우기·지우기 전 선택·대상과 캔버스 포커스를 확인하고 실제 작업물 대신 폐기용 이미지와 픽셀을 쓴다. 복사·붙여넣기 시험 준비에서 클립보드를 덮어쓸 수 있음을 사전에 알리고, 필요한 내용을 따로 저장하지 못하면 해당 시험은 중단한다. 예기치 않은 픽셀 변경은 반복하지 않고 중단 및 실행 취소/폐기용 파일 재시작을 안내한다. 폴더 원복이 이미지 복구를 하지 않는다는 점을 분명히 한다.

## DS-03 — 패키지와 교체

기존 Python 빌더는 70개와 표의 신규 키 형식만 추가로 허용한다. 고정 SDK `79de0b0b087546e684afd23f97223f7a7bc392da`를 Git 객체에서 읽는 방식을 유지한다. 0.3.0 기준 ZIP은 해시로 식별해 변경 없이 비교한다. U1/U2 검사도 확대하되 이전 기록과 자산은 보존한다. 새 ZIP은 기존 파일을 덮지 않는다.

첫 사용자 시험 전 별도 버전별 안내를 전달한다. 해시·경로 식별이 안 되면 교체하지 않는다. Studio를 트레이까지 종료한 상태에서 기존 제품 폴더만 Plugins 밖에 백업 후 동일 경로 교체. 기존 슬롯의 변경 또는 불명은 버튼 실행/재배치 전에 중단한다. 모두 유지됐을 때만 폐기용 이미지에서 브러시→이동의 실제 전환부터 확인한다. 원복은 Studio 종료 상태에서 식별한 이전 제품 폴더만 돌려놓는다. 프로필 변경·자동 설치·실제 사용자 데이터 접근·GitHub 공개/푸시 없음.
