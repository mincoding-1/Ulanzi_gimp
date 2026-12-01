# Phase 04 — WU-01(발행 WU-001) 독립 구현 재감사

- Mode: `wu_candidate_audit`. 범위: 119개 단일 교체 ZIP의 U1/U2 개발 증거와 U3 사용자 시험 안내. Phase 05/06의 최종 대상 관찰·결정, 전달, Windows 설치, Studio 네이티브 키 해석, D200H/mstsc/GIMP 동작은 이 결정의 대상도 관찰 결과도 아니다.
- 대상: `04_implementation_WU-001_v2.md` (`88303202d393a7c35780b32acb6f6b5bc4fa4a8798c1be444dc6d9537def370a`), 호스트 `.work/gimp-advanced-catalog/lead-engineer/implementation-v2/source.sha256` (`6241ca0480eb7c552eb0af22f3d3293e200075a7fc483b710a1a5ec413ac7c05`) 및 대응 `source/`. 최종 ZIP은 같은 Main 상위 경로의 `implementation-v1/Ulanzi_gimp-0.6.0-beta1.zip` (`651633cea485447ff6f0d442fad05a1eb398b7381851b08fecafbfdbff1c8703`). 제품 Git에 아직 HEAD가 없어 동결 목록과 실제 제품 파일로 소스 대상을 식별했다. 괄호 값은 SHA-256이다.
- 기준: `_pipeline_state.json`에 사용자 승인이 기록된 `02_plan_v2.md` (`6188812f6ebb4d93941d7ec269e4c528b24eed7fe206579feaa17cba18b25439`), `02_plan_review_attempt-002.md` (`977b2db48b255d91b4f5550d5e11480f23f9f26e734fbe1390001000eb571838`), `03_step_WU-001.md` (`7ae4e5bb5bc1e54c3961a99775527f5d4730bc2a3d0e415d9d6a7f08e6b79131`), `03_validation_contract.md` (`3cb1b6fa79d9323e606802bda88b86d0a3e018cf24682a6382f21a424267c292`), `03_step_audit_WU-001.md` (`2d4001f8cc8050daf3801f71e71448c266bb98f9378c282adc982f798cc2fa81`, `STEP_DESIGN_PASS`), 제품 AGENTS/Architecture, 활성 Profile 및 Manual60.
- 직전 결정: `04_impl_audit_WU-001.md` (`48f2808c1d3c964329b7b4f78444a45a04a2f8d5b0bd4d2596c187a242495cdb`, `WU_TECHNICAL_NON_ACCEPTANCE`). 재감사 트리거는 사용자가 GIMP의 병합 기본값을 변경하도록 했던 안내를 실제로 정정한 것이다. 단순한 보고서 개정이 아니다.

## 관찰과 증거 적용성

- **동일성 및 영향 범위:** v1 목록(`05e0bc42292b241795e0c4db2696ccca11fb65093a534eed704adc479b02c07d`)과 v2 목록 각각 130개 파일의 실바이트를 동결본과 대조했고, v2 파일 모두 실제 제품과 일치했다. 두 목록의 경로 집합은 같으며 해시가 바뀐 유일한 파일은 `docs/advanced-catalog-test.md`(v2 `387dcef0ea2fa40b234f30910cc2e8ca1d6a87a9c6409cb72403745c3938a537`)다. 파일 diff도 35행 병합 시험 한 행뿐이다. 실제 `scripts/build-plugin.py:29–92`의 패키징 입력과 ZIP 멤버에 이 안내는 없다. 빌더·검사기·카탈로그·PNG·HTML/JS는 불변이다.
- **U1 및 DS-01:** 최종 ZIP의 해시를 다시 계산하고 ZIP의 단일 제품 루트, 중복 없는 131개 멤버, CRC 및 선행 Inspector `file-comparison.log`의 131개 멤버 해시 전부와 일치함을 확인했다. 동결 소스 대응 멤버와 포함 SDK/라이선스의 고정 common-html 객체 `79de0b0b087546e684afd23f97223f7a7bc392da` 바이트도 확인했다. 따라서 직전 감사의 동일 ZIP 재생성 및 생성 런타임 매핑 비교가 적용된다. 해시를 확인한 0.5.0 기준 ZIP(`84d5109af2ce0686854945362c46a261f4e740e8f0445eb1603ad3cda8506272`)과 현 후보로 `check-update.py`를 읽기 전용 재실행해 동일 제품과 기존 96개 등록·행·리소스·런타임 보존, 정확히 23개 추가를 다시 확인했다. 실제 ZIP에서 만든 선행 `zip-icons.png`를 열어 23개 표기 및 고정 배율 4개에 키가 함께 보임을 확인했다. 백틱의 이름 대 문자 비교 오류는 선행 로그에 보존되어 있으며 후속 `icons.log`와 이미지가 Step의 U+0060 표기를 뒷받침한다. 이는 원본 PNG 관찰이며 Studio 표시 확인은 아니다.
- **U2 및 경고:** 실제 ZIP 진입점에 해당하는 `plugin/app.html`의 SDK/매핑/앱 로드와 `plugin/app.js`의 등록 `run`·OPEN 가드를 읽었다. URL/대상이나 검사 기대값의 변경 없이 동일한 ZIP과 동결 `test-plugin.mjs`가 확인되어, 선행 Inspector의 패키지 추출본/포함 SDK/모의 WebSocket 관찰을 재사용한다. 그 관찰은 119개 매핑 및 동일 액션 두 슬롯의 실행당 1회, 비실행·미등록·연결 불가 시 무전송, 복구 때 과거 요청 무전송 및 새 입력만 1회를 구별한다. 기존 Delete 및 신규 즉시 편집 3종의 매니페스트 경고도 동일하며 실제 안내 7–10행은 첫 입력 전에 폐기 자료와 해당 효과를 알려준다. U2는 이번에 다시 실행하지 않았으며 Studio 키 해석·도움말 가독성을 입증하지 않는다.
- **U3 준비:** 실제 안내 14–18행의 해시/위치 확인, 빈 설치 위치, 백업/원복과 불명 시 중단, 재배치 전 슬롯 일치 및 기존 이동 버튼 양성 관문은 유지된다. 22–43행은 두 입력원을 동등한 초기 상태에서 분리하고 신규 23개 결과를 구별한다. 도구 상자 생성/실제 전면 이동, 정확한 배율·보기 복원, 필터 대조와 취소, 링크 원본, 패스/견본 및 독립적인 레이어·마스크 표식 판별은 그대로다. 유일한 변경인 병합 행을 아래와 같이 평가했다.

## 직전 P1 닫힘 — 병합 옵션 변경 없이 시험

GIMP 3.2.2 원본 `app/actions/image-commands.c:948–959,1547–1562`를 확인했다. 창은 기존 세 병합 옵션으로 초기화되며, 확정 콜백은 이 세 값을 구성에 기록한 다음 병합한다. `app/dialogs/image-merge-layers-dialog.c:174–191`에서 OK만 그 콜백을 호출하며 다른 응답은 창을 닫는다. 따라서 문서가 폐기용이라는 점만으로 수정된 옵션의 기본값 기록을 막을 수 없다는 선행 P1은 타당하다.

실제 `docs/advanced-catalog-test.md:35`는 이제 ‘보이지 않는 레이어 버리기’가 **처음부터 꺼져 있고 다른 옵션도 바꾸지 않을 때만** 별도 사용자 확정을 허용한다. 켜짐 또는 불명일 때는 **설정을 바꾸지 않고 취소**하며 병합 결과를 `미확인`으로 둔다. 옵션 창 표시와 확정 전 레이어 수·내용 불변, 확정한 경우 가시 두 레이어만 병합되고 숨김 레이어가 보존되는 판별도 유지한다. 이는 Plan의 설정·프로필 변경 제외, U3 계약의 끔 확인 후 확정 및 설계 감사의 기존 값 유지 조건을 충족한다. 직전 P1은 닫혔고 이 범위의 다른 P0/P1 또는 필수 개발 증거 누락은 발견되지 않았다.

**Disposition: `WU_TECHNICAL_PASS`**

다음 책임은 Main(lead-engineer)이다. 활성 Profile에 따라 이 정확한 대상과 결정·증거를 인수하고, 별도 권한과 최종 대상 관찰이 필요한 검증을 관리한다. 이 결정은 후속 관찰·전달·기기 조작을 수행하거나 승인하지 않는다.

**증거·자원:** 현재 Inspector 실행은 읽기 전용이며 새 스크래치나 잔류 프로세스가 없다. `.work/gimp-advanced-catalog/inspector/impl-v1/`의 `audit-observations.log`, `file-comparison.log`, `icons.log`, `zip-icons.png`, `merge-option-source.log`는 보존하여 Main에 인계한다. Main 소유 `.work/gimp-advanced-catalog/lead-engineer/implementation-v1/`와 `implementation-v2/`, `.work/gimp-retouch-navigation/lead-engineer/implementation-v2/`의 기준 ZIP, `.work/gimp-shortcut-inventory/lead-engineer/v1/gimp-3.2.2.tar.xz` 및 제품 AGENTS에 고정된 로컬 SDK를 수정하지 않았다. Main은 후속 재현·관찰의 의존이 끝나고 필요한 증거를 보존한 뒤에만 범위별 임시 사본을 정리한다.
