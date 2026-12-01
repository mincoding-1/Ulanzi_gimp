# WU-01 — 기본 액션 카탈로그 설계 v1

Target Work Unit: WU-01. Main 직접 작성. 입력: 승인된 `02_plan.md` v2(C1–C3), `02_plan_review_attempt-002.md`, 제품 기준 및 로드맵의 `0.0.1` 실기기 관찰. 기존 제품에는 기능 소스가 없다. 기존 실험 패키지는 변경하지 않는다.

## DS-01 — 이름과 등록

패키지 폴더 `com.ulanzi.ulanzigimp.ulanziPlugin`, 플러그인 UUID `com.ulanzi.ulanzistudio.ulanzigimp`, 액션 UUID는 여기에 `.<id>`를 붙인다. 실험 패키지와 다른 ID를 사용해 실험 배치나 설정을 덮어쓰지 않는다. 하나의 `Ulanzi_gimp` Studio 카테고리에서 `도구 · 이동`처럼 표시 이름의 접두어로 분류한다. 고유한 ID와 이름, 기본 상태, 아이콘을 제공한다. D200H `Keypad`, Windows, 수동 배치만 대상으로 하며 멀티 액션은 비활성화한다. 아직 검증되지 않은 항목은 테스트 ZIP에서 검증 후보로 제공하고, 설치 안내에서 실기기 지원으로 주장하지 않는다.

## DS-02 — 키 매핑과 입력

`catalog/actions.json`이 ID·분류·표시 이름·기본 GIMP 키·Studio 전송 문자열의 단일 원본이다. 빌드가 배열을 검증하고 매니페스트 및 배포용 JS 매핑으로 변환한다. WebView가 공식 HTML SDK를 로드하고, `onRun`에서만 이벤트의 `uuid`를 고정 Map에 조회한다. 아는 UUID이고 연결이 열린 경우 해당 문자열로 `hotkey()`를 한 번 요청한다. 알 수 없는 UUID, 설정·배치·키다운/업 이벤트, 연결 없음은 전송하지 않는다. 실제 Studio 또는 RDP 효과를 확정할 수 없으므로 실패·불명 시 자동 재시도, 중복 전송, 대체 키 동시 전송은 없다. 키는 OS 포커스를 따르므로 사용자가 GIMP 캔버스에 포커스를 둘 책임과 텍스트 입력 중 사용 금지를 안내한다. 파일 명령은 기존 GIMP 단축키를 그대로 사용하고, 내보내기 `Ctrl+E`는 이전 대상에 다시 내보낼 수 있음을 안내한다.

아래 기본 키는 GIMP 3.2.2 `app/tools/gimp*tool.c` 등록과 `app/actions/{select,edit,view,image,file,layers}-actions.c`에서 확인했다. Windows `Ctrl+C` 형식은 공식 SDK 문서 근거, `M` 외 실제 UI 조합 지원은 미확인이다. `Shift+=`는 US 배열에서 `plus`를 만드는 초기 후보이고 `-`는 `minus` 후보이며 Studio 3.4.16의 키 해석과 RDP 레이아웃은 문서로 확인되지 않았다. Beta 첫 묶음에서 특수키·숫자·복수 수정키를 우선 확인한다. 실패하면 실제 기본 단축키와 동등함이 확인되는 입력만 다시 시도할 후보로 삼고, 승인을 받은 검증 기준은 바꾸지 않는다.

| 분류 | ID: 표시 이름 = GIMP 기본 키 → Studio 요청(다를 때만) |
|---|---|
| 도구 | `move`: 이동 = M; `crop`: 자르기 = Shift+C; `rotate`: 회전 = Shift+R; `scale`: 크기 조절 = Shift+S; `paintbrush`: 브러시 = P; `pencil`: 연필 = N; `eraser`: 지우개 = Shift+E; `bucket-fill`: 채우기 = Shift+B; `gradient`: 그라디언트 = G; `color-picker`: 색상 추출 = O; `text`: 텍스트 = T |
| 선택 | `rectangle-select`: 사각형 선택 = R; `ellipse-select`: 타원 선택 = E; `free-select`: 자유 선택 = F; `fuzzy-select`: 퍼지 선택 = U; `select-all`: 전체 선택 = Ctrl+A; `select-none`: 선택 해제 = Ctrl+Shift+A; `select-invert`: 선택 반전 = Ctrl+I |
| 편집 | `undo`: 실행 취소 = Ctrl+Z; `redo`: 다시 실행 = Ctrl+Y; `cut`: 잘라내기 = Ctrl+X; `copy`: 복사 = Ctrl+C; `paste`: 붙여넣기 = Ctrl+V |
| 보기 | `zoom-in`: 확대 = plus/KP_Add → Shift+=; `zoom-out`: 축소 = minus/KP_Subtract → -; `zoom-100`: 100% 보기 = 1; `zoom-fit`: 창에 맞추기 = Ctrl+Shift+J |
| 파일 | `new-image`: 새 이미지 = Ctrl+N; `open`: 열기 = Ctrl+O; `save`: 저장 = Ctrl+S; `export`: 내보내기 = Ctrl+E |
| 레이어 | `new-layer`: 새 레이어 = Ctrl+Shift+N; `duplicate-layer`: 레이어 복제 = Ctrl+Shift+D |

## DS-03 — 재현 가능한 전달물

제품 `scripts/build-plugin.py`에 명시적 고정 SDK 경로와 신규 출력 ZIP을 제공한다. 확인 대상은 `common-html`의 고정 커밋 `79de0b0b087546e684afd23f97223f7a7bc392da`에서 읽은 5개 JS와 라이선스다. 빌드가 SDK Git 커밋 객체에서 파일을 읽어 로컬 변경이 유입되지 않도록 하며 네트워크 요청이나 의존성 설치를 하지 않는다. 제품 HTML/JS, 카탈로그, 매니페스트, PNG 아이콘 및 SDK 라이선스만 패키징한다. 새 출력 경로를 요구하고 기존 배포 파일에 쓰지 않는다. SDK 누락, 매핑 오류, 빌드 실패는 전달 금지다. 검증 계약에 따라 정해진 소스에서 별도 경로로 만든 재생성본과 전체 파일 목록 및 내용 해시를 비교한다.

실기기 확인은 사용자 Windows에서만 하고, Main은 승인된 Beta 시점에 신규 ZIP을 서버 다운로드 경로에 배치한다. 제품 코드/설치물에는 상태 수집, 파일 접근, 설정 저장이나 Windows 설치 자동화가 없다. 운영·검사 방법은 제품 안내에 둔다. [검증 계약](03_validation_contract.md) C1–C3가 완료 기준이다.
