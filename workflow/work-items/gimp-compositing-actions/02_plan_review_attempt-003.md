# Phase 02 — Plan v3 독립 검토

**Mode:** `plan_review`  
**Disposition:** `READY_FOR_USER_DECISION`

## 검토 대상과 권한

유일한 현재 대상은 `02_plan_v3.md` (SHA-256 `106242f91436e0ce901408e3cd964a9ef357b6556453fe66478bb194d2c7ba88`)이다. 승인된 `01_conception.md` v1 (SHA-256 `e8a8a14274ea5ac73c84dbf5f8e4086e784a6bf2b95436ef66c84a76343b26b5`), `_pipeline_state.json` (SHA-256 `aac8d565d4c2162223bf0fc9e827a73e87ac0b23a76ee283ea0396319f09faa2`), 제품 Architecture 기준과 로드맵, Coding OpenCode Profile 및 Manuals 30/60/70을 적용했다. 상태의 일부 요약에 v1 표기가 남아 있지만 `references.plan`, 이번 위임, v3의 선행 관계가 같은 현재 후보를 지정한다. Conception 범위만 승인되어 있고 Plan 승인과 Beta 선택·효과 권한은 미결정이다.

## 선행 이력 및 마지막 P1

- 최초 `02_plan_review.md`(v1 `REVISION_REQUIRED`, 실측 SHA-256 `76d93caea47646ed56f8b0758bab4a7fae18f40c3c3ca083816e19d09569e2f9`) → 직전 `02_plan_review_attempt-002.md`(v2 `REVISION_REQUIRED`, 실측 SHA-256 `19d349b61ff287c3e963ad2cb151c4803cc290d442737e3cd7f8dc2348e21f3a`) → 이번 v3 순서다. v2 결정이 인용한 v1 결정 해시와 현재 v1 결정이 일치한다. 두 결정의 본문·상태의 이력과 파일 수정 시각 순서가 일치한다. 두 결정은 수정하지 않았다.
- 직전 결정의 P1은 `02_plan.md`에서 v1 검토 원문을 재현할 수 없었던 이력 충돌이었다. 현재 원래 경로 `02_plan.md`에서 v1 결정의 `5a0ed6caa73d790be540a6f2be18c847241afc6274cc14b27877784f534e8139`를 재현했고, 당시 `02_plan.md`에서 검토한 v2는 `02_plan_v2.md`에서 v2 결정의 `acee0ba8435e26fa4f4d2cd5c5068f9c2ead2a4f4e5b1d0ca4d710c1826b4e97`를 재현했다. v2 결정의 당시 경로 기록은 그대로 두면서 v3 마지막 문단이 현재 보존 경로를 연결한다. 로컬 수정 시각도 v1 결정, v2 결정, v2 별도 보존, v1 원래 경로 복원, v3 순이며 원본 식별은 시각이 아닌 해시에 근거한다.
- 독립 diff에서 v2→v3는 제목과 이력 설명만 바뀌었다. 재검토 사유는 문구 변경이 아니라 정확한 선행 Plan 원본 두 건을 실제로 다시 확인할 수 있다는 새 근거와 별도 후속 경로다. Manual30의 후속 경로와 Manual70의 대상 재현·선행 관계 요건을 충족하므로 **이력 P1을 닫는다.** 두 선행 비수용 결정은 역사적 판정으로 남는다.

## 요구와 관찰 계약 대조

- **범위 및 WU-01:** Conception의 기존 46개에 신규 5개만 추가하는 단일 교체 ZIP, 같은 제품 폴더·UUID와 기존 액션 ID·배치, D200H 버튼 전용 요구를 하나의 소스·최종 패키지 수용 대상으로 묶었다. GIMP 3.2.2 보존 소스 `file-actions.c:79–83`, `edit-actions.c:147–151,212–222`, `view-actions.c:231–236`에서 레이어로 열기, 전경·배경 채우기, 픽셀 지우기, 안내선 표시의 기본 키를 Conception과 대조했다. 기본 키는 확인되나 Studio의 `Ctrl+Alt`, 문장부호 해석과 실제 RDP 전달은 미확인이다. GIMP 상태 읽기·설정 변경이나 별도 브리지는 대상이 아니다.
- **U1/U2 — 로컬·통합:** 보존 `0.3.0-beta1` ZIP의 실측 SHA-256 `ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23`은 `gimp-editing-catalog/06_delivery.md`와 일치한다. 단일 루트 `com.ulanzi.ulanzigimp.ulanziPlugin`, UUID `com.ulanzi.ulanzistudio.ulanzigimp`, D200H Keypad 46개, 기준 ZIP과 현재 카탈로그·앱 HTML/JS 바이트 일치 및 고정 `common-html` 객체 존재를 읽기 전용으로 확인했다. `plugin/app.js:3–10` 및 `scripts/test-plugin.mjs:95–153`의 `run`·등록·OPEN 경계와 SDK 호출/프레임 관찰은 이번 검사의 출발점이다. v3는 최종 ZIP과 고정 입력 재생성 비교, 기존 객체·매핑·리소스·런타임 보존과 정확히 5개 추가, 최종 ZIP 실제 진입점에서 독립 기대값으로 51개·동일 액션 두 슬롯의 실행당 한 요청과 비실행·미등록·끊김·재연결 후 비재생을 요구한다. 기존 46개 검사나 모의 SDK 결과로 51개 또는 실제 GIMP 결과를 대신할 수 없다.
- **v1 P1 두 건 및 U3:** v3 15·17행은 무선택 시 전체 편집 대상이 지워질 수 있다는 경고를 최종 ZIP의 해당 매니페스트와 첫 지우기 전 Studio의 실제 도움말 양쪽에서 확인하도록 한다. 현재 빌더 `scripts/build-plugin.py:41–46`은 키만 `Tooltip`에 넣고 공식 SDK `manifest.md:110`은 이를 목록에 표시되는 도움말로 정의하므로, 별도 제품 안내나 ZIP 문구만으로 Studio 관찰을 대체할 수 없다. Main의 첫 Beta 시험 전 안내는 폐기용 이미지에서의 중단·실행 취소/재시작을 포함하며 플러그인 폴더 복구와 별개다. 두 채우기 각각을 동등한 시작 조건의 키보드·Deck 시험으로 나누어 선택 안은 지정 색으로, 밖은 그대로인지 판별하므로 잘못된 색·무동작·전체 채우기를 통과시키지 않는다. 레이어 추가와 새 문서 열기, 선택 영역만 투명해지는 지우기와 전체 지우기, 같은 위치에 다시 나타나는 안내선과 제거를 구분한다. v1의 두 제품 P1은 닫힌 상태를 유지한다.
- **대상·효과 한계:** Phase 06은 최종 ZIP Windows 사본의 해시·실제 설치 위치, 교체 전후 슬롯 대조와 일치 시 기존 버튼 양성 관찰, 신규 각각의 폐기용 이미지상 GIMP 결과가 필요하다. 이전 `06_user_feedback.md`는 이전 판의 사용자 보고일 뿐 이번 배치나 동작의 증거가 아니다. Beta RUN 제안은 별도 승인과 Phase 05 최종 Validator 관찰·Main 결정 이후 새 이름의 ZIP 한 개와 SHA-256만 지정 다운로드 경로에 전달하는 범위다. Windows 교체·복원은 사용자만 하고 동일 제품 폴더에 한정한다. 해시·대상 불명은 미교체, 슬롯 차이·불명은 실행·재배치 전 중단, 불명 효과는 자동 재시도하지 않는다. 자동 설치·프로필 접근·덮어쓰기·게시·푸시는 제외된다. 미실행·지원 불가·양쪽 실패는 성공이 아니다.

## 결론과 다음 책임

차단 발견 없음. 이 결정은 Phase 02의 기술 준비성에 한정한다. 새 빌드·테스트 실행, Windows·Studio·D200H·RDP 관찰, 사용자 파일 접근 및 전달은 수행하지 않았으며 구현 수용이나 실기기 성공을 판정하지 않는다. Main(Lead Engineer)이 Profile과 Manual30에 따라 이 정확한 v3와 Beta RUN의 최대 효과 범위를 사용자 결정에 부치고, 승인 전 Phase 03 및 전달을 진행하지 않는다. 상태의 과거 요약 문구는 Main이 검토 결과를 소비할 때 현재 참조와 맞출 수 있다.

Inspector가 만든 scratch 또는 잔류 프로세스는 없다. 기존 기준 ZIP(`.work/gimp-editing-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip`)과 GIMP 소스(`.work/gimp-shortcut-inventory/lead-engineer/v1/`)는 Main, SDK(`.work/setup-gimp/project-foundation/initial-host/sdk/`)는 Foundation에서 Main으로 인계한 참조 자원이다. Main이 후속 비교·재현에 필요한 근거와 고정 입력을 보존하고 사용 중인 작업이 없음을 확인할 때까지 유지한다.
