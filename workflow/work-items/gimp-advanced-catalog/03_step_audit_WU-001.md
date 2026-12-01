# Phase 03 — WU-01(발행 WU-001) 독립 설계 감사

- Mode: `step_design_audit`. 범위: Ulanzi_gimp의 기존 96개를 보존하고 23개를 추가하는 단일 교체 ZIP의 DS-01–03 및 U1–U3. 구현·통합·전달·실기기 수용은 이 결정의 범위가 아니다.
- 검토 대상 SHA-256: `03_step_WU-001.md` `7ae4e5bb5bc1e54c3961a99775527f5d4730bc2a3d0e415d9d6a7f08e6b79131`; `03_validation_contract.md` `3cb1b6fa79d9323e606802bda88b86d0a3e018cf24682a6382f21a424267c292`.
- 기준: 승인 `01_conception.md` `a55f15cc84b1b03b263e122de0cc60ab4578888ee9ad15ab3535e0e10f6561cd`, `02_plan_v2.md` `6188812f6ebb4d93941d7ec269e4c528b24eed7fe206579feaa17cba18b25439`, 독립 Plan 결정 `02_plan_review_attempt-002.md` `977b2db48b255d91b4f5550d5e11480f23f9f26e734fbe1390001000eb571838`. `_pipeline_state.json:7–10`의 이 Plan에 대한 사용자 승인, Beta RUN 범위 및 Phase 03 대상이 일치한다. 제품 AGENTS와 Architecture 기준은 상태 읽기·브리지 없이 대상 경로에서 확인하도록 요구한다. 최초 Step 감사이며 Phase 02 결정은 선행 검토이지 이 Step의 수용 근거를 대신하지 않는다.

## DS-01 — 23개 키의 근거

제품 `docs/research/gimp-shortcuts-3.2.2/inventory.csv`의 SHA-256 `b20a4f5b0f5260ad8b2acbf34f1ae02b839321a28fe034d0bc5cb460fc195a2f`를 확인했다. 호스트 `.work/gimp-shortcut-inventory/lead-engineer/v1/gimp-3.2.2.tar.xz`(`6c5f8cbabe081f405633a2d32b79a08166aeb7b43c7f548391608dc0d0de71be`)에서 다음 `app/actions/` 선언을 직접 대조했다. Step의 모든 신규 행은 승인 의도 및 Linux GIMP 기본 키와 일치한다.

| 릴리스 소스 | GIMP 액션과 키 |
|---|---|
| `dialogs-actions.c:46,163,201,209` | `dialogs-toolbox` Ctrl+B, `dialogs-brushes` Ctrl+Shift+B, `dialogs-gradients` Ctrl+G, `dialogs-patterns` Ctrl+Shift+P |
| `view-actions.c:106,125,372,380,428,436` | `view-zoom-1-16` Shift+5, `view-zoom-1-8` Shift+4, `view-zoom-8-1` 4, `view-zoom-16-1` 5, `view-zoom-revert` grave, `view-reset` exclam |
| `filters-actions.c:531,739,746` | `filters-offset` Ctrl+Shift+O, `filters-reshow` Ctrl+Shift+F, `filters-repeat` Ctrl+F |
| `image-actions.c:138,156`; `file-actions.c:85,121` | `image-properties` Alt+Return, `file-open-as-link-layers` Ctrl+Alt+Shift+O, `image-merge-layers` Ctrl+M, `file-show-in-file-manager` Ctrl+Alt+F |
| `paths-actions.c:246`; `tools-actions.c:47`; `context-actions.c:202,206`; `select-actions.c:61`; `layers-actions.c:140` | `paths-selection-from-paths` Shift+V, `tools-swap` Shift+X, `context-swatch-foreground-previous` 9, `context-swatch-foreground-next` 0, `select-cut-float` Ctrl+Shift+L, `layers-anchor` Ctrl+H |

기준 SDK 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`의 `js/ulanziApi.js:326–329`는 요청 문자열을 `keylist`에 넘기며 네이티브 키를 해석하지 않는다. 따라서 U+0060, `Shift+1`(해당 배열에서 `!`), `Alt+Enter`(GIMP `Return`), `Ctrl+Alt+Shift+O`를 포함한 요청값은 U2에서 정확한 문자열로 확인할 수 있는 후보이고, Studio·Windows·RDP에서의 해석은 U3에 남는다. 96개 기준과 합친 UUID 접미사 및 요청 문자열 각각 119개가 중복되지 않았다. 이는 배열·포커스·OS 충돌 부재의 근거가 아니다. 예를 들어 `text-tool-actions.c`에도 Ctrl+B가 있으므로 텍스트 편집을 벗어난 캔버스 포커스 전제가 필요하다. 대체 키 동시 전송이나 불명 효과 재시도는 근거가 될 수 없다.

## DS-01/03 및 U1/U2 — 기준과 실행 가능성

`../gimp-retouch-navigation/06_delivery.md`가 식별한 호스트 `.work/gimp-retouch-navigation/lead-engineer/implementation-v2/Ulanzi_gimp-0.5.0-beta1.zip`의 SHA-256 `84d5109af2ce0686854945362c46a261f4e740e8f0445eb1603ad3cda8506272`를 직접 확인했다. 108개 파일, 단일 루트 `com.ulanzi.ulanzigimp.ulanziPlugin`, 제품 UUID `com.ulanzi.ulanzistudio.ulanzigimp`, `Ulanzi_gimp`, 버전 `0.5.0`, 96개 카탈로그/등록을 확인했다. ZIP과 현재 체크아웃의 대응 카탈로그·아이콘·HTML/JS, 고정 Git 객체의 포함 SDK·라이선스 바이트가 각각 일치했다. 제품에 HEAD가 없으므로 이 비교는 실제 작업 트리와 식별된 ZIP 기준이다. ZIP과 108개 바이트가 일치하는 기존 추출본으로 현재 Node 검사를 한 번 실행해 96개 매핑과 비활성/연결 사례 통과를 재확인했다. 새 ZIP을 시험한 것이 아니다.

`plugin/app.js`는 등록 `run`과 OPEN에서만 한 번 `hotkey`를 호출한다. 그대로 둔 실행 코드·SDK와 달리 생성 매핑은 기존 항목을 변경하지 않고 신규 23행을 추가한다. 현재 빌더/검사기는 96개 또는 직전 70→96 비교에 맞춰져 있다. 현재 그대로 119개를 승인할 수 있다는 뜻이 아니라, U1의 정확한 기준 해시·96개 불변·23개만 추가 및 안전 경로/재생성 비교와 U2의 독립 기대값·실제 ZIP HTML/SDK·허용/금지 이벤트·두 슬롯·복구/무재생 관찰을 구현하는 출발점이다. 실제 실행 옵션과 제품/호스트 경로는 `docs/build.md` 및 제품 AGENTS에서 확인했다. U1/U2의 개발 및 Phase 05 최종 ZIP 관찰은 모두 남는다.

## DS-02/03 및 U3 — 양성 결과와 중단·복구

- **패널:** `gimpsinglewindowstrategy.c:91–142`는 없는 도구 상자의 생성, 기존 도구 상자 조회, 일반 패널 올리기/추가를 구별한다. `gimpmultiwindowstrategy.c:68–75`는 올리는 경로다. 도구 상자 생성 또는 다중 창의 실제 전면 이동, 나머지 세 탭의 표시·선택을 보는 기준은 기존 가시성·무동작·Ctrl+B 텍스트 효과를 성공으로 세지 않는다. 안전한 초기 상태가 없으면 미확인이다.
- **보기·편집:** 상태바 배율 표시 형식(`gimpscalecombobox.c:323–335`)은 요구한 네 배율을 표현한다. 이전 줌은 `view-actions.c:845–851`의 실제 되돌릴 배율을 각 입력 전 다른 두 값으로 확인할 수 있다. 빠른 연속 줌은 이전 값 저장을 묶을 수 있으므로 화면의 실제 이전 값 확인이 단순 입력 순서 기록보다 중요하다(`gimpdisplayshell-scale.c:164–179`). 보기 초기화는 반전/회전 양쪽을 바꾸는 표시 전용 콜백에 맞는다. 문서 치수, 선택의 경로 모양으로 대체, 다른 두 이전 도구 복귀, 원격 파일 위치를 각각 독립적으로 식별한다. 병합은 옵션 창과 확정 전 미편집을 먼저 판별하며 사용자만 확정한다. 숨김 버리기가 이미 꺼진 조건을 사용해 프로필 설정 변경 없이 가시 병합 및 숨김 레이어 보존을 비교할 수 있다(`image-commands.c:932–964,1540–1562`).
- **필터:** 오프셋과 Re-Show는 각각 올바른 대화상자와 취소 뒤 확정 변경 없음으로 판별한다. Repeat의 `WITH_LAST_VALS`와 Re-Show의 `INTERACTIVE`는 별개이며 최근 설정이 없으면 Repeat도 창으로 갈 수 있다(`gimpgeglprocedure.c:300–350`). 비기본 오프셋(+12) 설정을 각 입력 전 새로 이력에 남기고 기본값 대조는 그 전에 하는 조건은 창 표시·기본값·무동작을 양성으로 세지 않는다. 이력 저장이 성립하지 않는 환경은 관찰 한계로 남기며 설정 변경으로 강제하지 않는다.
- **견본과 링크:** `context-commands.c:107–131,924–1062`에서 전경색의 색 인덱스를 찾아 활성 컬러맵/팔레트 편집기에서 이동한다. 즉 임의의 세 RGB 색이나 그리드 탭 선택만으로는 부족하다. 활성 편집기의 순서와 가운데 전경색을 입력마다 확인하고 실제 전경색이 각각 인접색, 배경은 불변이라는 계약은 이 차이를 구별한다. 예컨대 RGB 문서의 열린 팔레트 편집기에 세 고유한 순서의 색을 두면 경쟁 컬러맵을 피할 수 있다. 링크는 `file-commands.c:148–166`의 별도 링크 모드와 `file-open-dialog.c:267–291`의 기존 문서 삽입에 맞는다. 링크 전용 레이어 속성의 `Linked image` 원본(`layer-options-dialog.c:424–438`)을 변경 없이 볼 수 있으므로 창 제목이나 보이는 픽셀만으로 일반 가져오기를 성공으로 세지 않는다.
- **플로팅·마스크:** 잘라내어 띄우기는 단일 편집 가능한 알파 레이어에서 원본의 선택 내부 제거와 새 연결 항목의 같은 표식을 함께 검증한다(`select-actions.c:192–196`). 고정은 선택된 플로팅 항목의 실제 연결 대상을 사용하고 보임/겹침에서만 결합한다(`layers-commands.c:907–919`, `gimplayer-floating-selection.c:129–155`). 폐기용 마스크를 단독 선택한 붙여넣기로 그 마스크에 플로팅 항목을 준비할 수 있다(`edit-commands.c:384–405`). 일반 레이어와 마스크의 각 대상 좌표에 구별되는 표식을 요구하므로 단순 제거, 잘못된 대상, 픽셀 본체의 변경을 통과시키지 않는다.
- **권한과 순서:** DS-02/03과 명시적으로 적용되는 Plan v2:13,25가 해시/위치/빈 대상 확인, Studio 완전 종료, 식별된 이전 폴더만 백업, 병합·덮어쓰기 금지, 재배치 전 슬롯 비교와 별도 기존 버튼 양성을 함께 요구한다. 슬롯 불일치·불명 또는 기존 버튼의 무반응·이미 기대 상태·이상 효과에서는 후속 실행/재배치/신규 시험을 중단한다. 첫 실기기 입력 전 즉시 편집 3종·병합 사용자 확정·링크 의존성을 경고하고 폐기 데이터만 쓴다. 원복도 사용자가 Studio 종료 후 식별된 새 폴더만 밖으로 이동하고 확인된 빈 위치에 식별된 백업만 복구한다. 설치 원복은 GIMP 편집 취소가 아니다. Validator는 기기를 조작하지 않고 동일 ZIP과 사용자 원본을 관찰한다. 이전 0.5.0 사용자 보고를 새 키나 새판 슬롯 유지에 전이하지 않는다.

## 결정

P0/P1 차단 사항 없음. 정적 기본 키, 확인된 기준 ZIP 및 실행 구조에 근거하여 설계와 구별 가능한 관찰 기준이 충분하다. 위의 초기 상태 예시는 구현/시험 시 적용 가능한 방법이며 추가 범위가 아니다. Studio 네이티브 해석·교체 슬롯·실기기 효과는 아직 관찰되지 않았다.

**Disposition: `STEP_DESIGN_PASS`**

다음 책임은 Main(lead-engineer)이다. 활성 Profile Phase 04 및 Manual50/60에 따라 이 설계로 직접 구현하고 실제 후보와 개발 증거를 식별하여 독립 WU 감사를 요청한다. 이 결정은 전달, 사용자 폴더 접근, Windows 변경 또는 기기 조작을 승인하지 않는다.

Inspector 스크래치·프로세스 잔류 없음. 호스트에서 읽은 기존 GIMP 원본 디렉터리, 0.5.0 기준 ZIP/추출본 디렉터리 및 `.work/setup-gimp/project-foundation/initial-host/sdk/common-html`은 Main 관리 자원이다. 후속 소스·기준 비교와 재현에 필요하므로 보존하며, 의존 작업 종료 및 필요한 원본·증거의 보존 확인 후에만 Main이 정리한다.
