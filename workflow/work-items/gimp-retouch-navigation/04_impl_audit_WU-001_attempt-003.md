# Phase 04 독립 구현 재감사 — gimp-retouch-navigation / WU-01

- Mode: `wu_candidate_audit`, 세 번째 평가(WU-001 발행명). 대상: `04_implementation_WU-001_v3.md`(SHA-256 `2f8ab96ccd842280b3e5ef008dedecc91bc869f4e0703ad2b578af6b003aeea3`), `host:.work/gimp-retouch-navigation/lead-engineer/implementation-v3/source/` 및 `source.sha256`(목록 `d5a8e4b16a6f8bfe6ae4b86cd58b7c3d3abda72139cb268ec3e261d0c97fc83b`), 실제 `product:docs/retouch-navigation-test.md`, 그리고 같은 Main 작업 루트의 `implementation-v2/Ulanzi_gimp-0.5.0-beta1.zip`(`84d5109af2ce0686854945362c46a261f4e740e8f0445eb1603ad3cda8506272`).
- 기준: `01_conception.md`, 승인 `02_plan.md` v1(`5997b7d5be7a274a02224703992d23bb728e19082464b135ac7a0102df103e07`), `02_plan_review.md`의 `READY_FOR_USER_DECISION`, 현행 `_pipeline_state.json`의 Plan 승인 및 한정 Beta RUN. `03_step_WU-001.md` DS-01/02와 기본·v2·v3 검증 계약의 해시를 `03_step_audit_WU-001_attempt-003.md`의 `STEP_DESIGN_PASS`에 대조했다. 기본 계약의 창 맞춤 행만 v2+v3으로 대체한다. 제품 AGENTS 및 제품 기준 → 온톨로지 → 원칙 → 아키텍처 가이드, 활성 Profile과 Manual60을 적용한다.
- 범위: 구현 및 Phase 04 개발 관찰, U3 사용자 시험 안내의 적합성. Windows/Studio의 단축키 해석, D200H 및 RDP를 거쳐 실제 GIMP에 나타난 효과, Phase 05/06 최종 관찰·결정과 전달·베타 준비는 이번 판단의 대상이 아니다.

## 재감사 계기와 근거 적용성

직전 `04_impl_audit_WU-001_attempt-002.md`는 `WU_TECHNICAL_NON_ACCEPTANCE`였다. 기존 버튼 시험에서 이동 도구가 선택되는 동시에 예상 밖 효과가 발생할 때 중단 조건이 빠졌기 때문이다. 이번에는 그 조건을 변경한 실제 안내가 새 평가 계기다. v2 후보 보고서와 스냅샷 목록의 해시는 직전 결정과 동일하다. v2·v3 스냅샷은 각각 목록에 있는 정확히 107개 파일이고, 각 파일을 해당 목록과 대조했다. v3 목록은 제품 대응 파일 107개와도 일치한다. v2→v3 변경은 `docs/retouch-navigation-test.md:10` 한 줄뿐이며, 현행 안내 SHA-256은 `74c96aa26419171291afe5004c0f6a7064ddf5b623226dd471d201c062fb4`이다. 실제 `scripts/build-plugin.py`는 카탈로그, HTML/JS, PNG 및 고정 SDK 객체에서 패키지를 구성하며 안내 파일은 입력도 ZIP 멤버도 아니다. 후보와 0.4.0 기준 ZIP의 SHA-256을 각각 직전 관찰과 대조했고, 후보 내부 108개 경로·바이트 해시도 직전 독립 `impl-v2/files.log`와 전부 일치했다. ZIP, 빌드 입력, 검사 코드 및 승인 기준에 변화가 없어 해당 ZIP의 독립 개발 실행 결과를 재사용한다.

## 요구별 판단

- **U1 충족.** 직전 독립 감사의 고정 `common-html` 객체 `79de0b0b087546e684afd23f97223f7a7bc392da` 재생성 ZIP은 후보와 SHA-256 및 108개 내부 경로·내용이 일치했다(`impl-v2/checks.log`, `files.log`). 안전한 단일 설치 루트, 파일 참조 및 고유 등록 UUID 96개, 기준 ZIP(`0f660bcd874ad51079fc074ded2b706db3a858af9ac542831dcf1d4427999688`) 대비 동일 폴더·플러그인 UUID와 기존 70개 등록·행·매핑·리소스·런타임 및 지우기 경고 보존, DS-01의 신규 26개만 추가를 확인한 근거가 적용된다. 생성 매핑의 기존 70개 쌍과 신규 26개 표 대조도 `impl-v2/delta.log`에 남아 있다. 정적 보존은 실제 슬롯 배치 유지의 증거가 아니다.
- **U2 충족.** 직전 독립 감사가 동일 ZIP 추출본의 HTML이 불러오는 실제 SDK와 앱을 모의 WebSocket에서 실행했다. 변경되지 않은 `scripts/test-plugin.mjs`는 카탈로그와 별개의 기대값을 사용하고 핫키 API 호출과 핫키 프레임 전송 시도를 각각 계측한다. 96개 등록 실행과 같은 액션의 두 슬롯에서 각각 1회, 미등록·외부/비실행 이벤트에서 0회, 연결 전·종료 후 호출·시도·예외 0, 모의 복구 후 이전 요청 0·새 입력 1의 근거가 적용된다(`impl-v2/checks.log`와 직전 결정). `plugin/app.js`의 등록 맵 조회와 `OPEN` 조건은 그대로이며 대체 키 동시 요청이나 이전 입력 재시도 경로가 없다. SDK 연결 프레임은 핫키와 구분한다. 실제 Studio나 원격 효과에 대한 관찰은 아니다.
- **시각 확인(기능 검사와 별도).** 보존된 `impl-v2/zoom-{25,50,200,400}.png` 각각이 현행 ZIP에서 해당 등록 `Icon` 및 상태 이미지가 가리키는 멤버와 바이트 일치함을 대조한 뒤 직접 열었다. 각 이미지에 `25% / Shift+3`, `50% / Shift+2`, `200% / 2`, `400% / 3`이 읽힌다. 나머지 신규 22개 PNG와 참조는 앞선 감사에서 직접 본 버전과 동일하므로 그 시각 근거를 유지한다. 이는 ZIP 이미지 관찰이며 Studio/D200H 화면 관찰이 아니다.
- **U3 준비 — 직전 P1 해소.** 승인 Plan §Beta RUN과 DS-02가 요구하는 기존 버튼의 중단 관문을 실제 안내 4단계(`:10`)에서 직접 확인했다. 슬롯이 모두 동일할 때만 폐기용 이미지에 캔버스 포커스를 두고 브러시에서 기존 이동 버튼을 한 번 시험한다. 통과 조건은 **이동 도구로 바뀌고 다른 예상 밖 효과가 없음**이다. 이동 도구가 선택됐더라도 예상 밖 효과가 하나라도 생기면 추가 버튼 실행·재배치·신규 시험을 모두 중단하고 시작 상태와 결과를 알리며 같은 입력을 반복하지 않는다. 슬롯 차이·불명, 처음부터 이동 도구, 무반응도 여전히 통과하지 않는다. 따라서 직전 결정의 구체적 반례(이동 선택과 이상 효과 동시 발생)가 신규 시험으로 넘어가지 않는다.
- **U3 나머지 준비 및 한계.** 안내 `:7–11`의 해시/설치 위치 관문, 수동 백업·빈 위치만 교체·병합/덮어쓰기 금지, 재배치 전 슬롯 대조, 식별된 이전 폴더만 복원 및 GIMP 이력 비복구가 유지된다. `:15–37`은 같은 초기 조건의 키보드/Deck 별도 시험, 이상 효과 중단, 신규 26개 구별 결과, 강제 이력의 독립 일반 대조, 창 맞춤의 두 크기·양축·입력 직전 크기 연동 줌 OFF·안정된 동일 화면에서 100% 유지와 ±4px 대조, 미실행/미확인 기록을 유지한다. 이는 실기기 시험 안내의 적합성이지 U3 효과 충족 판정이 아니다.

차단 발견 없음. 직전 P1은 v3 안내에서 닫혔으며, 선행 결정과 실패 근거는 그대로 보존한다.

**Disposition: `WU_TECHNICAL_PASS`**

다음 책임: Main(Lead Engineer)이 승인 Plan과 Profile에 따라 정확한 최종 타깃의 Phase 05 Validator 관찰을 요청하고 그 근거로 통합 결정을 내린다. 이번 통과는 해당 관찰이나 이후 전달·실기기 결정 및 효과 권한을 대신하지 않는다.

실행 자원: 이번 읽기 전용 확인에서 새 스크래치(`host:.work/gimp-retouch-navigation/inspector/impl-v3`)나 잔류 프로세스를 만들지 않았다. 선행 Inspector 소유 `host:.work/gimp-retouch-navigation/inspector/impl-v1/` 및 `impl-v2/`의 시각·검사 근거와 초기 실패 기록은 변경하지 않았다. Main 소유 `host:.work/gimp-retouch-navigation/lead-engineer/implementation-v{1,2,3}/`, 선행 0.4.0 기준 ZIP 및 고정 SDK는 그대로다. 소유자는 후속 관찰·회귀 등 참조 의무가 끝나고 필요한 근거를 보존한 뒤 소유 범위에서 정리할 수 있다. 이 Decision 외 제품·상태 변경, 설치·Windows·장치·사용자 폴더 접근, 전달 또는 Git 변경은 없었다.
