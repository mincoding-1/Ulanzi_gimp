# WU-01 — 96개 통합판 설계

Target Work Unit: WU-01(발행 WU-001). Main 직접 설계. 적용 기준: 사용자 승인 `02_plan.md`, `02_plan_review.md`, `03_validation_contract.md`. 현재 0.4.0 패키지와 사용자의 실기기 보고는 새 ZIP의 증거가 아니다. 이전 전달판은 해시를 고정해 비교하며 변경하지 않는다.

## DS-01 — 카탈로그 및 키

설치 폴더 `com.ulanzi.ulanzigimp.ulanziPlugin`, 플러그인 UUID `com.ulanzi.ulanzistudio.ulanzigimp`, 카테고리 `Ulanzi_gimp`, Windows D200H/Keypad, 멀티액션 비활성을 유지한다. 70개 기존 매니페스트 객체(지우기 경고 포함)·카탈로그 행·매핑·리소스·HTML/JS·SDK를 유지한다. 매니페스트 버전 `0.5.0`, 사용자 전달 `Ulanzi_gimp-0.5.0-beta1.zip`. 표의 26개만 뒤에 추가한다. 이름에 분류 접두어를 붙이고 개별 PNG로 해당 키를 표시한다.

| 접미사 | 분류 · 이름 | GIMP 기본 → 새 Studio 요청 후보 |
|---|---|---|
| `airbrush` | 도구 · 에어브러시 | `A` |
| `ink` | 도구 · 잉크 | `K` |
| `mypaint-brush` | 도구 · MyPaint 브러시 | `Y` |
| `smudge` | 도구 · 문지르기 | `S` |
| `dodge-burn` | 도구 · 닷지·번 | `Shift+D` |
| `blur-sharpen` | 도구 · 흐리게·선명하게 | `Shift+U` |
| `scissors-select` | 선택 · 지능형 가위 | `I` |
| `zoom-tool` | 도구 · 확대 도구 | `Z` |
| `shear` | 도구 · 기울이기 | `Shift+H` |
| `transform-3d` | 도구 · 3D 변형 | `Shift+W` |
| `cage-transform` | 도구 · 케이지 변형 | `Shift+G` |
| `handle-transform` | 도구 · 핸들 변형 | `Shift+L` |
| `brush-size-decrease-10` | 브러시 · 크기 10 줄이기 | `{` → `Shift+[` |
| `brush-size-increase-10` | 브러시 · 크기 10 늘리기 | `}` → `Shift+]` |
| `brush-opacity-decrease-10` | 브러시 · 도구 불투명도 10 낮추기 | `Ctrl+<` → `Ctrl+Shift+,` |
| `brush-opacity-increase-10` | 브러시 · 도구 불투명도 10 높이기 | `Ctrl+>` → `Ctrl+Shift+.` |
| `zoom-25` | 보기 · 25% 보기 | `Shift+3` |
| `zoom-50` | 보기 · 50% 보기 | `Shift+2` |
| `zoom-200` | 보기 · 200% 보기 | `2` |
| `zoom-400` | 보기 · 400% 보기 | `3` |
| `center-canvas` | 보기 · 캔버스 가운데로 이동 | `Shift+J` |
| `fit-window-to-image` | 보기 · 창을 이미지에 맞추기 | `Ctrl+J` |
| `strong-undo` | 편집 · 강제 실행 취소 | `Ctrl+Shift+Z` |
| `strong-redo` | 편집 · 강제 다시 실행 | `Ctrl+Shift+Y` |
| `action-search` | 도구 · 명령 검색 | `/` |
| `open-layers-panel` | 레이어 · 레이어 패널 열기 | `Ctrl+L` |

근거는 GIMP 3.2.2 제품 인벤토리와 공식 소스의 도구 등록 및 `tools`, `view`, `edit`, `dialogs` 액션이다. 키의 대체 표기(숫자패드 등)는 패키지에서 호출하지 않는다. 문장부호의 조합은 미국 배열에서 대응하는 물리 키 후보이며 다른 배열 및 Studio/RDP에서 확인되지 않았다. 버튼 한 번에 키 한 요청만 보낸다. 다른 동작/불명 시 자동 재시도나 후보 문자열 동시 전송을 하지 않는다. 설정 변경이나 별도 브리지를 추가하지 않는다.

## DS-02 — 빌드와 안전한 교체

기존 고정 `common-html` Git 객체 `79de0b0b087546e684afd23f97223f7a7bc392da` 기반 빌더를 96개와 표의 신규 키 형식에 한해 확장한다. 현재 지우기 경고 예외는 그대로 둔다. 모의 추출본 테스트의 기대값은 표에서 독립 전사한다. 0.4.0 기준본 대비 행·액션 객체·실행 파일과 나머지 자산 보존을 별도 검사한다. 현재 또는 이전 배포 파일을 덮지 않는다.

제품 실행기는 그대로 둔다. 명령 검색은 GIMP 검색창을 열 뿐 텍스트 입력·명령 실행을 하지 않는다. 사용자가 어떤 도구·레이어·입력란에 포커스를 뒀는지는 읽지 않는다. 첫 시험 전 폐기용 문서와 테스트 이력만 사용하도록 알리고, 강제 실행 취소·다시 실행은 한 번에 여러 약한 이력을 통과할 수 있음을 설명한다. 안전하지 않은 상태나 예상 밖 결과에서 재실행하지 않는다. 플러그인 폴더 복원은 GIMP 이력을 복구하지 않는다. 해시나 설치 위치 불명은 교체하지 않고, 슬롯 변화·불명은 버튼 실행/재배치 전 멈춘다. 정확한 동일 폴더 백업, 사용자 수동 교체, Studio 트레이 종료 후 복원, 무해한 기존 버튼의 양성 결과를 확인한 뒤 신규 시험으로 간다.
