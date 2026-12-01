# Phase 04 — WU-001 70개 통합판 구현 독립 재감사

**Mode:** `wu_candidate_audit`  
**Disposition:** `WU_TECHNICAL_PASS`

## 심사 대상과 적용 기준

- Main 직접 구현 v2 보고 `04_implementation_WU-001_v2.md` (SHA-256 `46eb69a63430d7255f12e1e83f884c8de5e784fccd0763d2fd6821a2786bbf6f`), 호스트 `.work/gimp-compositing-actions/lead-engineer/implementation-v2/source/`와 `source.sha256` (목록 SHA-256 `41a61845a5bba2b56a216102d6ddd0a064b0c02598ac53d5f1e1a9f5cb327a0d`), 제품 대응 파일, 같은 Work의 `implementation-v1/Ulanzi_gimp-0.4.0-beta1.zip` (SHA-256 `0f660bcd874ad51079fc074ded2b706db3a858af9ac542831dcf1d4427999688`)을 심사했다.
- `_pipeline_state.json`에 기록된 사용자 승인 `02_plan_v5.md` (`1414dc53280271bb3374573e0d463fd719f7845ae4a8de6d6a963b9f98edce2d`, 기술 검토 `02_plan_review_attempt-005.md`), `03_step_WU-001_v2.md` (`163308e98dde1f3b541dc44eeb14ac6404db02fd4d6e1c041798b2298664a4b0`), `03_validation_contract_WU-001_v2.md` (`0f6bcc3efbe543152930ef4b24becd824587ed7808204a8fe75066c3b0cd4e27`) 및 `03_step_audit_WU-001_attempt-002.md`의 `STEP_DESIGN_PASS`가 적용된다. 호스트·제품 AGENTS, 제품 Entry → Ontology → Constitution → Architecture Guide, 활성 Coding OpenCode Profile, Manual60을 적용했다.
- 직전 `04_impl_audit_WU-001.md`의 `WU_TECHNICAL_NON_ACCEPTANCE`와 그 대상 `04_implementation_WU-001.md`는 v1 기록으로 유지한다. 이번 재감사 이유는 일반 붙여넣기 대조와 두 대상 입력의 시험 조건을 연결하는 U3 안내의 실질 변경이다. 두 스냅샷에서 각각 목록 81개 파일의 경로·SHA-256 전부, 제품 트리에서 v2 목록 전부를 직접 대조했다. 목록 사이 유일한 변경은 `docs/compositing-catalog-test.md` (v2 `2cecdc88d8789990be7d87e792b6cb873b5baa4cd0cc3fa4e9309c728abcc032`), 실제 텍스트 변경도 33행 한 줄뿐이다. v1 목록과 ZIP 해시는 직전 감사의 대상 식별값과 일치했다.

## U3 — 직전 P1 종결, 장치 관찰 미실행

제품 안내 33행은 비중앙 고유 표식을 같은 크기의 테스트 캔버스에서 복사하고 원본 좌표를 먼저 기록한다. 일반 `Ctrl+V` 대조, 물리 키보드 제자리 붙여넣기, D200H 제자리 붙여넣기 **세 번 모두** 복사를 반복하지 않아 같은 클립을 사용하고, 같은 문서·동일 활성 레이어·무선택·동일 창 크기/확대율/스크롤 위치에서 시작한다. 일반 붙여넣기 좌표 기록 후 실행 취소하여 초기 상태를 복원하고, 키보드 시험 후에도 실행 취소하고 동일 상태를 확인한 뒤 D200H를 시험한다. 초기 상태 복원이 확실하지 않거나 예상 밖 효과가 나면 중단하고 기록한다. 공통 안내 7–10행의 폐기용 데이터·캔버스 포커스·클립보드 사전 저장·예상 밖 픽셀 변경의 반복 금지가 그대로 적용된다.

직전 감사가 확인한 GIMP 3.2.2 `app/core/gimp-edit.c:806–849,1061–1092`의 차이는 일반 붙여넣기의 뷰포트/대상 중심과 제자리 붙여넣기의 저장 오프셋이다. 조건을 고정하므로 별도 확대·이동 상태에서 일반 붙여넣기가 우연히 원본 좌표에 오는 이전 거짓 양성 경로가 닫힌다. 일반 붙여넣기가 원본 좌표와 달라야 하고, 두 입력은 **각각** 원본 좌표를 복원해야 한다. 일반 붙여넣기가 원본과 겹치면 해당 세트는 판정하지 않으며, 뷰포트 또는 원본 표식을 조정한 경우 세 시험을 새 동일 조건으로 처음부터 수행한다. Plan v5 U3, 계약 v2 18행 및 설계 감사의 동일 조건 대조를 충족한다. 직전 P1은 종결됐다.

안내 나머지는 그대로다. 7–18행은 지우기 경고를 끝까지 확인하지 못하면 중단, 이미지 실행 취소와 설치 원복 구분, 해시·경로·슬롯 일치 확인 및 재배치 전 안전 중단, 기존 브러시→이동 양성을 담는다. 22–38행은 입력별 초기 상태 및 결과, 일반 레이어/링크 구별, 다층 복제와 원본 보존, 레이어 양끝 선택, 채우기·지우기 안팎 대조, 입력마다 다른 초기 클립을 확인하는 보이는 내용 복사, 새 문서 붙여넣기 및 도구·보기 전환을 유지한다. 이는 U3 시험 준비의 심사다. Windows ZIP/설치 위치, 교체 후 슬롯과 실제 키 해석, Studio 경고 가독성, D200H 및 원격 GIMP의 신규 24개 효과는 관찰하지 않았다.

## U1/U2 — 동일 실행 대상의 개발 관찰 재사용

- **U1:** 제품 cwd에서 `/usr/bin/python3 -B`로 v2 동결 빌더 `files()`를 고정 SDK `common-html` Git 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`에 대해 실행했다. 별도 파일을 만들지 않고 `check-zip.py`의 경로 검사로 읽은 실제 ZIP과 메모리 재생성 결과 82개 경로·바이트가 모두 일치했다. 변경된 안내는 패키지 입력/멤버가 아니다. 실제 매니페스트에서 버전 0.4.0, 제품 UUID `com.ulanzi.ulanzistudio.ulanzigimp`, 70개 고유 액션 UUID 및 DS-02의 `Delete · 선택이 없으면 활성 레이어나 마스크 전체의 픽셀이 지워질 수 있습니다.`를 확인했다. 이전 독립 감사의 포함 자산/스크립트 및 0.3.0 대비 동일 설치 폴더·제품 식별자, 기존 46개 객체·매핑·자산·런타임 보존과 승인된 24개만 추가됐다는 대조는 해당 검사 입력 및 ZIP이 바이트 단위로 동일하여 적용된다. 비교 기준 ZIP의 해시 `ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23`도 재확인했다.
- **U2:** 실제 ZIP의 변경 없는 `plugin/app.js`에서 등록 UUID와 OPEN 가드를 확인했다. `scripts/test-plugin.mjs:106–164`의 HTML 순서 로드, SDK 핫키 호출과 핫키 프레임 시도 분리, 별도 슬롯과 상태별 단언을 확인했다. 직전 감사가 같은 ZIP과 일치하는 추출본에서 지정 Node로 확인한 독립 기대값 70개 각각과 두 슬롯의 요청 1회, 비실행·외부·미등록에 0회, 연결 전·종료 후 호출/핫키 프레임 시도/예외 0, 모의 복구에서 과거 0회·새 실행 1회는 동일 ZIP·검사 코드·기대값에 대한 근거다. 변경된 안내를 읽는 실행 경로가 없어 Node 검사를 중복 실행하지 않았다. 이는 로컬 SDK 요청 증거이며 Ctrl+Alt·문장부호 등의 Studio 해석, RDP 전달 또는 GIMP 동작을 증명하지 않는다.

## 다음 책임과 자원

Phase 04 차단 발견은 남지 않는다. 다음 책임은 Main(Lead Engineer)의 승인 Plan/Profile에 따른 정확한 대상의 Phase 05 통합 관찰 요청과 그 결과에 대한 Main 판단이다. 이 판정은 Phase 05/06 결정, 배포·설치 승인 또는 실기기 수용이 아니다. 제품 후보 편집, 전달, 사용자 폴더·Windows·장치 접근, 네트워크 및 설치는 하지 않았다.

Inspector scratch `.work/gimp-compositing-actions/inspector/impl-v2/`는 생성하지 않았고 잔류 프로세스는 없다. Main 소유 `.work/gimp-compositing-actions/lead-engineer/implementation-v1/`의 후보·스냅샷·재생성 ZIP·추출본·`files.log`와 `implementation-v2/`의 스냅샷 및 목록을 그대로 두었다. Main 소관 기준 ZIP `.work/gimp-editing-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip`, 고정 SDK `.work/setup-gimp/project-foundation/initial-host/sdk/` 및 GIMP 참조 `.work/gimp-shortcut-inventory/lead-engineer/v1/`도 유지했다. Main은 필요한 증거·재현 입력을 보존하고 후속 관찰 및 공유 사용 종료를 확인한 뒤에만 중복 로컬 자료의 정리를 판단한다.
