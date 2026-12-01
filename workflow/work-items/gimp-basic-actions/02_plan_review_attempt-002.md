# Phase 02 Plan Review — 기본 GIMP 액션 카탈로그

- **Mode:** `plan_review`
- **Subject:** `02_plan.md` Plan v2, SHA-256 `8c463ecba356b17cd2bfe6ddef274abe6b2b7123dbd4287d79b1639ddb9265e1`.
- **Basis:** 승인된 `01_conception.md` v1, SHA-256 `e59420be18b70fe9259b20391e4397e8ed96733fca6dabe6e60c3e51ea8bb5c5`; 제품 `AGENTS.md`, `docs/project/Architecture/{README,ontology,constitution,architecture_guide}.md`와 `docs/project/roadmap.md`; 활성 Coding OpenCode Profile, Manual30/55/60. Plan과 Beta RUN 범위는 아직 사용자 승인 전이다.
- **History:** `02_v1_review_return.md`는 v1 검토 결과에 대한 Main의 기록이며 공식 발행된 선행 Decision은 없다. 이 검토는 C1/C3가 실질적으로 변경된 v2를 대상으로 한다.

## 요구사항 및 증거 평가

- **범위·의존성:** Conception의 도구 11, 선택 7, 편집 5, 보기 4, 파일·레이어 6개를 합해 33개다. WU-01은 후보별 추적, Studio에서 발견·수동 배치, 명시적인 실행에만 매핑된 기본 키 한 번 요청, 재현 가능한 설치 ZIP을 한 사용자 흐름으로 연결한다. 단축키 사용자 지정, 자동 배치, 상태 읽기, 브리지는 포함하지 않는다. 제품 Git에는 아직 커밋이나 카탈로그 구현이 없다. 설계·구현은 Lead Engineer 책임이며 최종 패키지가 Phase 05/06 확인 대상이 된다.
- **기술 근거·한계:** 호스트의 `host:.work/gimp-basic-actions/lead-engineer/reference/`에 있는 GIMP 소스 사본에서 이동 `M`, 다시 실행 `<primary>Y`, 확대 `plus`/`KP_Add`, 축소 `minus`/`KP_Subtract`를 확인했다. GIMP 기본값은 Studio의 Windows 표기를 증명하지 않는다. 준비된 SDK/common-html HEAD는 제품 AGENTS의 고정 리비전과 일치하며 SDK 문서의 Windows 핫키 호출 예시와 Keypad `onRun`을 확인했다. 로드맵의 보존된 데모 ZIP 해시는 기록과 일치하고, 데모 소스는 해당 액션 `onRun`에서 `$UD.hotkey("M")`을 호출하며 SDK는 WebSocket 요청을 구성한다. 실기기에서 Studio에 액션이 나타나고 원격 GIMP가 이동 도구로 바뀌었다는 근거는 사용자의 해당 버전 보고에 한정한다. 수정키·숫자·특수키 또는 새 패키지에 전이하지 않는다.
- **C1/C2 — 이전 패키지 추적 지적 해소:** WU 검사와 Phase 05에서 소스 스냅샷과 고정 SDK로 생성한 별도 ZIP의 전체 파일 경로·내용을 전달본과 비교한다. 단순히 그럴듯한 ZIP을 검사하는 것과 다르며 컨테이너 타임스탬프까지 같아야 할 이유는 없다. C2는 그 최종 ZIP에 포함된 실제 SDK와 진입점을 통해 발생하는 요청을 관찰하므로 소스 자체의 문자열 검사와 다르다. 노출 액션의 한 번 전송과 미등록·비실행 이벤트의 무전송을 검증하되, Studio 설치·키 변환이나 원격 효과를 확정하지 않는다.
- **C3 — 이전 무동작 지적 해소:** 실제 대상에서 목록 발견과 배치, 항목별 양성 결과와 동등한 초기 상태, 각 입력 전 초기 상태 복원을 요구한다. 둘 모두 기대 결과가 나타나야 하므로 무동작 일치는 통과하지 않는다. 파일 동작은 테스트 이미지·경로만 사용한다. 최종 ZIP 해시와 항목별 사용자 결과를 연결하며, Validator는 원본 보고와 식별자를 관찰하되 직접 장치를 조작한 것으로 보고하지 않는다. 수정본은 다시 검증하고, 미실행은 제외나 지원 근거가 아니며, 남은 관찰이 불가능하면 완료를 보류한다.
- **권한·복구:** 제안된 효과는 새 이름의 ZIP을 지정 다운로드 경로에 놓고 사용자가 Windows에 수동 설치·확인하는 데 한정된다. 기존 설정 보존, 이번 테스트 버튼/제품 폴더만 제거하는 안내, 발생 여부가 불명인 효과의 자동 재시도 금지가 명시돼 있다. 기술 준비 판단은 Plan 승인, 구현 수용, 배포·설치·Git 권한 또는 실기기 성공을 뜻하지 않는다. 이번 검토에서 제품 검사, 하드웨어 조작, 설치, 전달, 사용자 데이터 접근을 수행하지 않았다.

**Findings:** 진행을 막는 결함 또는 계획상 필수 관찰 누락 없음.

**Disposition:** `READY_FOR_USER_DECISION`

**Next responsibility:** Main(Lead Engineer)이 이 Decision을 Plan v2에 연결하고, Phase 03 이전에 사용자에게 Plan 및 명시된 Beta RUN·전달 범위 승인을 요청한다. 승인 전에는 설계 단계나 전달 효과를 개시하지 않는다.
