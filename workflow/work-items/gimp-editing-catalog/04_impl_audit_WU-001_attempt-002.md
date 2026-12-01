# WU-01 — Phase 04 독립 구현 재감사 (attempt-002)

- **Mode:** `wu_candidate_audit`. WU-01(발행 WU-001), `04_implementation_WU-001_v2.md` SHA-256 `eb0b1b0fe864fe016e9402f66f6c6807500dae404477515202ef31f462fcc4d0`. 제품 HEAD 없는 작업 트리와 `host:.work/gimp-editing-catalog/lead-engineer/implementation-v2/source/`(동반 `source.sha256` SHA-256 `ade1f2c2b0a007dc849ba268734a66b097d66d696f155be28c047c296fb1c3ac`)를 대조했다. ZIP은 같은 상위 디렉터리의 `implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip`, SHA-256 `ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23`이다.
- **근거:** `02_plan.md` v1(`fc04c67ed845127382a9b209510afd875d9718be85f22c8b1d60976d1a6daef3`), `02_plan_review.md` 및 `_pipeline_state.json`의 후속 사용자 승인, `03_step_WU-001.md` v1(`ea46336869a423a7286bc86a9bea356469a23dd814d530b79b3115c5d678a40a`), `03_validation_contract_WU-001_v2.md`(`2a64cae263e620e3d8c1e8881f7864554db5bf1ec5076f3dcf17127cee59e84a`) 및 그 계약이 유지한 `03_validation_contract.md` v1(`c850e1c4b0ae6c760ee43857fc010b65a65cf2ad43aa3c96a9cae40ae8284068`), `03_step_audit_WU-001_attempt-002.md`의 `STEP_DESIGN_PASS`, 제품 AGENTS 및 Architecture 기준, 활성 Profile 및 Manual60.
- **직전 결정과 재감사 사유:** `04_impl_audit_WU-001.md`(`WU_TECHNICAL_NON_ACCEPTANCE`)는 C3의 첫 기존 버튼 시험과 원본 결과 수집을 P1으로 차단했다. 이번 변경은 표현 정리가 아니라 그 시험의 실행 전제·양성 판정 및 수집 대상 변경이다. `04_implementation_WU-001.md`의 v1 보존본부터 v2 보존본까지 각각 목록과 실제 파일 57개를 대조했으며, 작업 트리도 v2의 57개 경로·바이트와 일치했다. 유일한 변경은 `docs/editing-catalog-test.md`(v2 SHA-256 `ad31ceb16b11588f0adf94d86cb2274a843cf4c024129b16c02d723911032e5c`)의 8행과 23행이다.

## C3 — 직전 P1 해소 및 준비 범위

- **첫 실행의 안전성과 양성 대조.** `docs/editing-catalog-test.md:5–9`는 해시 및 설치 위치 식별, 교체 전후 슬롯–액션 기록, 버튼 실행·재배치 전 비교 및 불일치·불명 시 중단을 요구한다. 8행은 기존 버튼을 처음 누르기 전부터 폐기용 이미지와 `mstsc` 내 GIMP 캔버스 포커스를 요구하므로 입력란을 편집하는 상태는 제외된다(`README.md:10–14`의 전체 버튼 주의사항과도 일치). 구체 예시는 브러시에서 시작해 `도구 · 이동`으로 실제 전환되는 것을 관찰한다. 이미 이동 도구이거나 변화가 없으면 통과가 아니다. 따라서 입력이 전달되지 않은 기존 버튼을 단지 누르거나 배치가 보여도 양성이 되지 않는다. 그리기·드래그는 필요 없고, 기존 동작 실패 시 신규 시험으로 넘어가지 않는다. Studio 완전 종료와 이전 제품 폴더만 복원하는 경계도 유지된다.
- **원본 수집.** 23행은 Windows ZIP 해시·실제 설치 위치, 슬롯 번호와 액션 이름이 있는 교체 전후 목록 또는 캡처, 기존 버튼 시작 상태와 실제 결과, 신규 동작별 키보드/Deck의 각각의 결과와 미실행 표시를 요구한다. 단순히 ‘유지됨’이라는 회신과 재배치 전 슬롯 비교를 구별할 자료를 요청하므로 Plan C3·DS-02 및 유지된 C3 조건에 대한 직전 수집 결함이 해소됐다.
- **신규 8개 시험의 유지 조건.** 변경되지 않은 13–21행은 입력원마다 같은 초기 상태를 복원하고 기호 배열·실제 키를 기록하며 예기치 않은 효과를 반복하지 않는다. 크기는 `|S−D|>10` 및 ±10 여유를 두고 정확한 ±1만, 복원은 두 시작값 모두 정확한 `D`만, 인접 레이어는 C 단독 시작에서 B/D 단독 선택만 인정한다. 불투명도 50→49/51과 무관한 값 유지, 순서·픽셀 유지, 같은 선택 경계의 숨김·복귀를 구별한다. 이 판단은 C3 **안내 준비**에 한한다. Windows 사본·실제 설치 위치·기존 슬롯이나 원격 효과의 관찰을 대체하지 않는다.

## C1·C2 — 동일 대상에 한정한 개발 증거 재사용

- **C1.** 후보 ZIP 해시가 직전 감사와 동일하고, ZIP을 직접 읽어 CRC가 정상인 58개 내부 파일의 경로·해시가 `implementation-v1/files.log`의 목록과 같은 것을 확인했다. 가이드는 ZIP에 없으며 `scripts/build-plugin.py:21–73`의 패키지 입력에 포함되지 않는다. 동결본의 빌더·카탈로그·아이콘·HTML·런타임 등은 모두 불변이며 고정 SDK Git 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`를 확인했다. 따라서 직전 감사의 안전한 단일 루트, 독립 재생성 일치 및 0.2.0 기준본 대비 동일 설치 폴더·플러그인 UUID와 기존 38개 등록·매핑·자산·런타임 보존, 지정된 8개만 추가한 결과를 재사용한다. 기준 ZIP SHA-256 `26f337436b964c8b1045d7c0dce05f77628c3150bdb8333d410798a1ebd89724`도 직접 확인했다. 이는 교체 호환성의 패키지 전제이며 실제 슬롯 유지 판정이 아니다.
- **C2.** 실제 ZIP의 카탈로그·HTML 진입점·런타임이 v2와 일치하고, 생성 매핑의 신규 8개 키가 DS-01과 일치함을 직접 확인했다. `plugin/app.js:3–8`의 등록 UUID·OPEN 가드, HTML이 로드하는 SDK, ZIP과 검사 코드가 바뀌지 않아 직전 감사에서 실제 추출본으로 얻은 행위 증거가 적용된다. 즉 46개 각각 실행당 요청 1개, 동일 액션 두 슬롯의 각 실행 1개, 무관·비실행·연결 전후에서 요청 없음, 명시적 연결 복구 때 과거 요청 재생 없음과 복구 뒤 새 요청 1개다. 안내만 수정했으므로 동일한 빌드/Node 실행을 반복하지 않았다. `Shift+,`/`Shift+.`와 `PgUp`/`PgDown` 등의 Studio 및 Windows/RDP 해석은 이 증거로 확정하지 않는다.

## 결정과 인계

**Disposition: `WU_TECHNICAL_PASS`.** 직전 P1은 해소됐으며 이 Phase 04 범위의 다른 차단 결함은 없다. 다음 책임은 Main(Lead Engineer)에게 있다. 승인 Plan과 활성 Profile에 따라 이 식별된 후보의 Phase 05 통합 및 최종 대상 Validator 관찰을 준비한다. 이번 판정은 Phase 05/06 결정, 전달 효과, Windows 설치·실기기 동작, 실제 슬롯 보존 또는 출시 승인이 아니다.

이 재감사는 읽기 전용 대조로 수행했다. 최초 ZIP 엔트리 경로 가정과 `files.log` 요약행 처리로 보조 명령 두 번이 실패했으며, 실제 `plugin/` 경로와 목록 형식으로 대조를 완료했다. 새 Inspector scratch, 생성/추출 ZIP, 잔여 프로세스는 없다. Main 소유 `implementation-v1/` 및 `implementation-v2/`(후보·스냅샷·검사 근거), 선행 `host:.work/gimp-workflow-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.2.0-beta1.zip`, `host:.work/gimp-basic-actions/lead-engineer/reference/` 및 Foundation에서 Main으로 인계된 `host:.work/setup-gimp/project-foundation/initial-host/sdk/common-html`은 그대로다. Main은 필요한 증거를 보존하고 해당 검증·전달·선행 Work의 의존성이 끝난 뒤 정리를 판단한다.
