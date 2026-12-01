# Phase 02 — Plan v2 독립 검토

**Mode:** `plan_review`  
**Disposition:** `REVISION_REQUIRED`

## 대상과 검토 범위

- 현재 `02_plan.md` v2 SHA-256 `acee0ba8435e26fa4f4d2cd5c5068f9c2ead2a4f4e5b1d0ca4d710c1826b4e97`, 승인된 `01_conception.md` v1 SHA-256 `e8a8a14274ea5ac73c84dbf5f8e4086e784a6bf2b95436ef66c84a76343b26b5`, `_pipeline_state.json` SHA-256 `1ff4e9d1fa20df6b10732dff88f1e376735cc80f7f32bd5fa318710ed6974899`.
- 직전 `02_plan_review.md`(v1 `REVISION_REQUIRED`) SHA-256 `76d93caea47646ed56f8b0758bab4a7fae18f40c3c3ca083816e19d09569e2f9`. 최종 ZIP·실제 Studio 경고, 첫 시험 전 안내, 두 채우기의 선택 안팎 합격 조건을 추가한 것은 실질적 재검토 사유다.
- 제품 Architecture 기준, 로드맵, Coding OpenCode Profile, Manuals 30/60/70을 적용했다. 상태상 Conception만 승인되어 있고 Plan·Beta는 미결정이다. 새 빌드, Windows·Studio·D200H·RDP 실행, 사용자 자료 접근 및 전달은 하지 않았다. 아래 평가는 계획의 관찰 의무에 대한 것이지 후보 구현이나 실기기 성공 판정이 아니다.

## 제품 계약 검토 — 이전 P1 두 건은 닫힘

1. **지우기 도움말·사전 안내:** Conception 10행과 v1 발견 1에 대해 Plan v2 15·17행은 개발 및 Phase 05에서 최종 ZIP의 해당 액션 매니페스트에 무선택 시 전체 편집 대상이 지워질 수 있다는 경고를 확인하고, Phase 06에서 첫 지우기 실행 전에 실제 Studio의 지우기 액션 도움말에 그 경고가 보이는지 별도 확인하도록 요구한다. 현 `scripts/build-plugin.py:41–46`은 `Tooltip`에 키만 넣고, 보존 공식 SDK `550ab80c69285ecf259bd494a7fff767c14f0c0f`의 `manifest.md:110`은 이를 플러그인 목록에 표시되는 액션 도움말로 설명한다. 따라서 소스나 ZIP 문구만으로 실제 표시를 대체할 수 없다. 채우기·지우기의 활성 레이어/마스크 및 무선택 전체 적용 주의, 폐기용 이미지, 예상 밖 변경 시 중단 및 GIMP 실행 취소/폐기용 이미지 재시작을 Main이 첫 Beta 시험 전에 전달한다. 이는 플러그인 폴더 복원과 별개이며 Phase 07 인계로 미룰 수 없다.
2. **행동을 구별하는 U3:** Plan v2 15행은 전경색·배경색·기존 픽셀이 서로 다른 조건에서 각각의 채우기를 키보드와 Deck으로 동등한 초기 상태에서 별도 시험하고, 선택 안은 해당 색으로 바뀌되 밖은 유지하도록 요구한다. 잘못된 색, 무동작, 전체 채우기를 구분한다. 같은 행은 레이어 추가와 새 문서 열기, 선택 픽셀만 투명해지는 지우기와 전체 삭제, 같은 위치에 다시 나타나는 안내선과 제거를 구분한다. 보존 GIMP 3.2.2의 `file-actions.c`, `edit-actions.c`, `view-actions.c` 선언은 각각 `Ctrl+Alt+O`, `Ctrl+,`, `Ctrl+.`, `Delete`, `Ctrl+Shift+T`의 Linux 기본 키와 일치하나 Studio 키 해석의 증거는 아니다.
3. **U1/U2와 패키지 기준:** `06_delivery.md`가 가리키는 호스트 보존 0.3.0-beta1 ZIP의 SHA-256 `ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23`을 대조했다. 단일 루트 `com.ulanzi.ulanzigimp.ulanziPlugin`, UUID `com.ulanzi.ulanzistudio.ulanzigimp`, D200H/Keypad 46개와 현재 카탈로그·HTML·앱의 일치, 고정 `common-html` Git 객체의 존재를 확인했다. 기존 `plugin/app.js:3–10` 및 `scripts/test-plugin.mjs:95–153`은 Plan의 최종 패키지 비교, 단일 요청과 가드·비재시도 관찰에 적합한 출발점이다. 기존 46개 검사는 신규 51개 관찰을 대신하지 않고, 모의 SDK는 Studio 실기기의 증거가 아니다.
4. **효과 범위:** 현재 19–21행은 승인 후 Phase 05 관찰·Main 결정에 이어 Main이 `/home/ubuntu/다운로드/`에 새 이름의 ZIP 한 개와 해시만 전달하고 사용자가 Windows의 동일 제품 폴더만 교체·복원하는 제안이다. v1 검토에 기록된 효과 경계 및 Conception과 대조해 확대를 발견하지 않았다. 해시·대상 불명은 미교체, 슬롯 차이·불명은 실행·재배치 전 중단, 자동 재시도·프로필 접근·자동 설치·덮어쓰기·게시·푸시는 금지다. 이전 `06_user_feedback.md`는 이전 판에 대한 사용자 보고일 뿐 새 ZIP·배치·동작을 입증하지 않는다.

## 차단 발견 — 검토된 Plan 원본과 후속본의 경로 충돌

**P1 — 검토 대상 이력 보존.** 직전 결정은 `02_plan.md`를 v1, SHA-256 `5a0ed6caa73d790be540a6f2be18c847241afc6274cc14b27877784f534e8139`로 특정한다. 현재 그 경로에는 해시가 다른 v2가 있고, Work와 로컬 실행 경로에서 식별되는 v1 사본 또는 그 원본을 가리키는 레코드가 없다. 제품 Git에는 이력을 복구할 커밋도 관찰되지 않았다. Manual30 206행은 이미 검토된 Plan을 변경할 때 후속 경로를 요구하고, Manual70의 `Target Identity And Record Preservation`은 실제 검토된 대상과 선행 관계를 보존하도록 한다. 이 상태에서는 보존된 v1 결정이 가리키는 경로를 열면 다른 Plan이 나와 원래 검토 대상을 재현할 수 없다. v1 결정 요약은 그 결정의 관찰과 효과 경계 대조에 사용할 수 있지만 v1 Plan 원문은 아니다.

**다음 책임:** Main(Lead Engineer)이 Manual30/70에 따라 정확한 v1 원본의 보유 여부를 대조한다. 있다면 기록된 해시로 검증해 보존하고, 없다면 유실을 명시한다(요약으로 원문을 재작성하거나 기존 결정을 수정하지 않는다). 후속 Plan은 별도 경로에 두고 선행 결정 및 현재 후보를 명확히 연결한 뒤, 정확히 지정된 후속 대상에 대해 fresh 검토를 요청한다. 이 발견은 이전 두 제품 P1의 재개나 추가 기능 요구가 아니며 사용자 Plan/Beta 승인이나 전달 권한을 부여하지 않는다.

Inspector가 생성한 실행 파일·프로세스는 없다. 기존 보존 기준 ZIP(`.work/gimp-editing-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip`)과 GIMP 소스(`.work/gimp-shortcut-inventory/lead-engineer/v1/`)는 Main, SDK(`.work/setup-gimp/project-foundation/initial-host/sdk/`)는 Foundation에서 Main으로 인계된 참조 자원이다. 비교·재현에 필요한 증거와 고정 입력을 보존하고 사용자가 없는 것을 Main이 확인할 때까지 정리하지 않는다.
