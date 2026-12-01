# Phase 04 — WU-001 70개 통합판 구현 독립 감사

**Mode:** `wu_candidate_audit`  
**Disposition:** `WU_TECHNICAL_NON_ACCEPTANCE`

## 심사 대상과 적용 기준

- 첫 Phase 04 구현 감사. Main 직접 구현 보고 `04_implementation_WU-001.md` (SHA-256 `974227468aa3ac784c9270fd3c2c96d6748189da5ce0705579411d562f426401`)가 지정한 호스트 `.work/gimp-compositing-actions/lead-engineer/implementation-v1/`의 `Ulanzi_gimp-0.4.0-beta1.zip` (`0f660bcd874ad51079fc074ded2b706db3a858af9ac542831dcf1d4427999688`) 및 `source/`가 대상이다. 제품 Git에 HEAD가 없어 `source.sha256` (`388b3cbf22b63ace89b729ca4b4d542f36722ae655c5abcf9274f4411f8cb6e6`)로 소스를 식별했다. 목록 81개 전부를 동결 사본과 제품 대응 파일에서 해시 대조했다. U3 안내도 목록에 포함된다.
- `_pipeline_state.json`에 기록된 사용자 승인 `02_plan_v5.md` (`1414dc53280271bb3374573e0d463fd719f7845ae4a8de6d6a963b9f98edce2d`) 및 `02_plan_review_attempt-005.md`를 적용했다. 설계 기준은 `03_step_WU-001_v2.md` (`163308e98dde1f3b541dc44eeb14ac6404db02fd4d6e1c041798b2298664a4b0`), `03_validation_contract_WU-001_v2.md` (`0f6bcc3efbe543152930ef4b24becd824587ed7808204a8fe75066c3b0cd4e27`) 및 `03_step_audit_WU-001_attempt-002.md`의 `STEP_DESIGN_PASS`다. 승인 설계와 구현 판정은 별개다. 호스트·제품 AGENTS, 제품 Entry → Ontology → Constitution → Architecture Guide, 활성 Profile, Manuals 50/60을 적용했다.

## 관찰과 판단

**U1 — 개발 패키지 근거 충족.** 제품 cwd에서 `/usr/bin/python3 -B`로 동결 사본과 제품 각각의 `scripts/build-plugin.py` `files()`를 AGENTS의 고정 SDK Git 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`에 대해 실행했다. `check-zip.py:11–25`로 검증한 후보의 안전한 내부 경로·바이트 82개가 두 메모리 재생성 결과, 보존된 별도 `regenerated.zip` 및 기존 추출본(심볼릭 링크 없음)과 모두 같다. `06_delivery.md`가 식별한 보존 기준 ZIP 0.3.0-beta1의 SHA-256 `ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23`을 직접 대조했다. `check-update.py:25–48` 실행과 실제 생성 `plugin/actions.js`의 별도 대조에서 같은 설치 루트·제품 식별자, 기존 46개 등록 객체·카탈로그 행·요청 매핑·자산 및 런타임이 유지되고 DS-01의 승인 24개만 추가됐다. 신규 행의 접미사·분류·이름·양쪽 키 필드, 70개 고유 등록 UUID, 포함 자산 71개 경로의 PNG 시그니처 및 HTML 스크립트 참조를 확인했다. 후보 매니페스트의 지우기 Tooltip은 DS-02의 `Delete · 선택이 없으면 활성 레이어나 마스크 전체의 픽셀이 지워질 수 있습니다.`와 정확히 일치한다. Studio에서의 표시/가독성은 별도다.

**U2 — 개발 요청 근거 충족.** 실제 ZIP과 내부 바이트가 같은 추출본에 `/home/ubuntu/.local/bin/node`로 동결 `scripts/test-plugin.mjs`를 실행해 성공을 재현했다. 단순 종료 코드에 의존하지 않았다. 검사 6–32행의 별도 키 기대값(기존 46개는 기준판 매핑, 신규 24개는 DS-01과 대조), 106–119행의 실제 HTML 순서 SDK/앱 로드, 121–164행의 호출/핫키 프레임 분리 계측과 연결 상태별 단언을 확인했다. 70개 `run` 각각 정확한 요청 1회, 이동의 별도 두 슬롯 각각 1회, 외부·미등록과 등록 비실행 이벤트 0회, 연결 전·종료 후 등록 핸들러 호출 시 핫키 호출·프레임 시도·예외 0회, 모의 재연결 시 과거 요청 0회·새 실행 1회다. SDK ACK는 핫키와 구별했다. 변경 없는 `plugin/app.js:3–8`의 등록 UUID와 OPEN 가드가 관찰과 일치한다. 이 모형은 Studio 재기동/복구 능력, Ctrl+Alt·문장부호 등 실제 키 해석이나 GIMP 효과를 입증하지 않는다.

**U3 — 안내 준비 심사, 실기기 미실행.** 실제 제품 `docs/compositing-catalog-test.md` 7–18행은 폐기용 문서, 선택·편집 대상·캔버스 포커스 확인, 즉시 픽셀 변경 및 무선택 전체 영향, Studio 지우기 경고가 안 보이거나 잘릴 때 중단, 클립보드 덮어쓰기 사전 고지와 별도 저장 불가 시 시험 중단을 담았다. 예상 밖 픽셀 변경은 반복하지 않고 중지·실행 취소/새 폐기용 문서로 돌리며 폴더 원복과 이미지 복구를 구분한다. Windows 해시·경로 불명 시 교체 금지, 트레이까지 종료한 제품 단독 백업/교체/원복, 재배치 전 슬롯 대조 실패 시 실행 금지, 폐기용 이미지의 기존 브러시→이동 양성 확인도 있다. 22–38행은 키보드와 Deck 각각의 시작 상태와 결과 기록을 요구한다. 일반 레이어 가져오기와 링크/새 문서를 구분하고, 복제의 픽셀 표식·레이어 구조 및 원본 보존, 맨 위·맨 아래 선택, 채우기와 지우기의 안팎 차이(지우기 전 양쪽 불투명), 보이는 내용 복사의 입력별 다른 초기 클립 및 다른 가시 레이어 표식, 새 이미지 붙여넣기, 도구 및 보기 전환의 구별 결과를 제공한다. 다만 아래 비교 조건이 빠져 있다.

## P1 — 제자리에 붙여넣기의 일반 붙여넣기 대조가 동일 조건으로 묶이지 않음

`docs/compositing-catalog-test.md:33`은 별도 기준 복사본에서 같은 크기·무선택으로 일반 붙여넣기가 다른 좌표인지 확인하지만, 그 복사본과 실제 두 입력 시험에 **같은 클립, 붙여넣기 대상과 뷰포트 조건**을 유지하라고 하지 않는다. 22행의 초기 상태 리셋은 물리 키보드와 D200H 실행 사이에 적용되며 별도 일반 붙여넣기 대조까지 동일 조건으로 만들지 않는다. `02_plan_v5.md` U3의 일반 붙여넣기와의 구별 요구, 계약 18행 및 `03_step_audit_WU-001_attempt-002.md`의 같은 클립·크기·선택·대상·뷰포트 대조가 기준이다.

고정 GIMP 3.2.2 소스 tar (`6c5f8cbabe081f405633a2d32b79a08166aeb7b43c7f548391608dc0d0de71be`)의 `app/core/gimp-edit.c:806–849,1061–1092`를 직접 읽었다. 일반 붙여넣기는 뷰포트 또는 대상의 중심을 사용하고 제자리에 붙여넣기는 저장 오프셋을 사용한다. 예컨대 같은 크기 복사본이라도 기준 보기에서는 일반 붙여넣기가 원래 좌표와 다른 곳에 놓이고, 확대·이동된 시험 보기에서는 일반 붙여넣기가 원래 좌표에 놓일 수 있다. 그러면 실제 시험에서 잘못된 일반 붙여넣기가 원래 좌표에 나타나도 현 안내의 조건을 모두 만족하는 것처럼 보인다. 이는 확인된 안내의 구별력 결함이며, 후보가 잘못된 요청을 보냈다는 관찰은 아니다.

**종결 조건:** 같은 식별 클립 및 동등한 대상 문서·활성 대상·무선택·뷰포트에서, 각 입력의 초기 상태와 연결된 일반 붙여넣기 대조가 원래 좌표와 달라야 함을 사용자 안내에서 실행 가능하게 만든다. 보기나 원본 위치를 바꾸면 조정한 동일 조건에서 대조를 다시 확립하고, 일반 붙여넣기 결과가 원래 좌표와 겹치거나 비교 조건을 확인할 수 없으면 통과로 기록하지 않는다. 단순히 캔버스 크기나 원래 좌표 일치만 재진술하는 것은 종결이 아니다. 수정된 안내와 그 소스 식별, 변경 영향 확인을 fresh Phase 04 감사에 제출하면 된다. 이 종결을 위해 Phase 04에서 기기를 작동시킬 필요는 없다.

## 다음 책임 및 잔류 자원

`IMPLEMENTATION_WITHIN_ACCEPTED_DESIGN`: Main(Lead Engineer)이 승인받은 설계 안에서 위 사용자 안내를 바로잡고 변경 대상·근거를 식별하여 fresh WU 감사로 반환한다. 패키지 및 U1/U2 입력이 동일하면 영향 확인과 함께 그 근거를 재사용할 수 있다. 이 판정은 Phase 05/06 결정, 배포·설치 승인 또는 Windows/D200H/RDP 동작 판정이 아니다. Windows·장치·사용자 폴더 접근, 전달, 네트워크/설치 및 후보/제품 소스 변경은 하지 않았다.

Inspector scratch `.work/gimp-compositing-actions/inspector/impl-v1/`는 생성하지 않았고 잔류 프로세스는 없다. Main 소유 구현 후보·동결 소스·재생성 ZIP·추출본·`files.log`는 위 `implementation-v1/`에 남아 있다. 기준 ZIP `.work/gimp-editing-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip`, 인계된 고정 SDK `.work/setup-gimp/project-foundation/initial-host/sdk/` 및 GIMP 참조 `.work/gimp-shortcut-inventory/lead-engineer/v1/`도 유지했다. Main은 relied-on 근거 및 재현 입력을 보존하고 후속 감사/관찰 또는 공유 사용이 끝났음을 확인한 뒤에만 재생성 가능한 중복 자료의 정리를 판단한다.
