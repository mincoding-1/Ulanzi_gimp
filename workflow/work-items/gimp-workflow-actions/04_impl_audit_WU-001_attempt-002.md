# WU-001 — Phase 04 구현 재감사 (후보 v2)

- Mode: `wu_candidate_audit`. 대상은 Main(Lead Engineer)의 `04_implementation_WU-001_v2.md`(SHA-256 `593af5c815c7ce0fb3c83a84433ca237f1471f168e0704daaa372c0e141e0c95`), `host:.work/gimp-workflow-actions/lead-engineer/implementation-v2/source/` 및 `source.sha256`(목록 SHA-256 `7b963affe53dbd57200e8c8a34cce878e56fc459c5a3b7ff88e5cca2249530f9`), `host:.work/gimp-workflow-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.2.0-beta1.zip`(SHA-256 `26f337436b964c8b1045d7c0dce05f77628c3150bdb8333d410798a1ebd89724`)이다. 제품 Git HEAD는 없으며 현 작업 트리의 대응 파일을 확인했다.
- 직전 결정은 `04_impl_audit_WU-001.md`의 `WU_TECHNICAL_NON_ACCEPTANCE`다. `04_implementation_WU-001.md`와 그 결정에 식별된 v1 소스·ZIP이 비교 기준이다. 재감사 사유는 P1에 대응한 교체·시험 중단 분기의 실질 변경이다. 직전 결정은 보존한다.
- 근거는 `_pipeline_state.json`의 사용자 승인이 가리키는 `02_plan.md` v1(SHA-256 `048f58cae21624b09988c17d3f91b7c7816e96431986b9f6010a4747067cdc7e`)과 `03_step_audit_WU-001_attempt-002.md`의 `STEP_DESIGN_PASS`다. 해당 결정이 기록한 Plan·`03_step_WU-001.md`·`03_validation_contract.md`·`03_validation_contract_WU-001_v2.md`의 해시를 실제 파일과 대조했다. 계약 v1의 U1/U2 및 U3 식별·교체·배치·관찰 요건을 유지하고, 신규 5개 U3 시험표는 v2를 적용한다. 제품 AGENTS 및 Architecture 기준, 활성 Profile과 Manual60을 적용했다.

## 현행 대상과 근거의 적용성

- **후보 동일성:** v1/v2 스냅샷 각각의 전체 49개 파일 경로·개별 해시를 목록과 비교하고, v2의 49개를 제품 대응 파일과 대조했다. 실제 차이는 `docs/update-test.md` 하나뿐이다(현행 SHA-256 `7eec7cffab40fd24f983f18c550fa52cee6683ea453c77b682bbf6a12f35bd50`). 빌더가 읽는 카탈로그·HTML/JS·아이콘, 검사 코드, 그리고 위 후보 ZIP은 v1과 같다. 현행 스냅샷 `scripts/build-plugin.py`의 `files()`를 `/usr/bin/python3 -B`로 호출해 고정 SDK Git 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`와 생성한 바이트를 실제 ZIP에 메모리에서 대조했다. 유일한 내부 파일 경로 50개와 내용이 모두 같았고, 보존 `implementation-v1/files.log`의 개별 해시 50개와도 일치했다. 로그 끝 요약행을 해시로 읽은 첫 점검은 실패했으며, 실제 해시 행만 대조해서 확인했다. 안내는 빌드 입력이나 ZIP 내부 파일이 아니다.
- **U1 / DS-01·02:** 선행 0.1.0 beta1 보존본 SHA-256 `094432e797bba9bcb3435e6234716733cb5b550276e35349db8b067df649425b`를 다시 확인했다. 두 ZIP과 빌드 입력·비교 검사에 변화가 없어, 직전 독립 감사의 안전 추출 및 동일 설치 폴더·플러그인 UUID·카테고리·기존 33개 액션 객체/카탈로그/키 매핑/리소스 보존과 승인 5개만 추가됐다는 관찰을 재사용한다. D200H/Keypad 제약과 멀티 액션 비활성화, 새 PNG와 키 표기 및 별도 브리지·GIMP 상태 읽기 등 범위 밖 추가가 없다는 기존 근거도 같은 패키지에 적용된다. 이 호환성 비교는 실제 Studio의 버튼 배치를 관찰한 것이 아니다.
- **U2 / DS-01·02:** 실제 `plugin/app.js:3–10`의 등록 UUID 및 OPEN 조건을 확인했다. 추출 대상이던 ZIP과 독립 기대값을 쓰는 `scripts/test-plugin.mjs`가 그대로이므로, 직전 감사의 포함 SDK·HTML 진입점 실행 관찰을 재사용한다. 38개 지원 UUID의 실행당 정확히 1회 요청, 동일 액션을 넣은 두 슬롯의 각 1회, 미등록·비실행·연결 불가 시 무전송, 복구 시 과거 요청 미전송 및 다음 정상 실행 1회를 구별한 관찰이다. 이번에 Node 모의 검사를 반복하지 않았으며 그 근거는 Windows 키 해석·Studio 동작 또는 `mstsc` 전달까지 증명하지 않는다.

## U3 준비 및 직전 P1 종결

- `docs/update-test.md:3`은 전달 해시가 다르거나 확인 불가인 경우 및 ZIP·기존 폴더·설치 위치 식별이 불확실한 경우에 교체하지 않고 알리도록 한다. `:7–9`는 기존 슬롯 기록, 트레이 종료, 제품 폴더만 탐색 경로 밖에 백업, 동일 위치에 설치, 재배치 전 비교 순서다. `:9`는 슬롯 누락·변경·비교 불명확 시 **버튼을 누르거나 재배치하지 않고 시험을 멈춰** 차이를 알리도록 한다. `:10`에서 모두 유지된 경우만 무해한 기존 버튼 실행을 허용하며, 기대 결과가 없으면 신규 시험에 진입하지 않는다. `:11`의 원복은 Studio를 닫은 뒤 제품 폴더만 다루고 이전 폴더가 불명확하면 이동하지 않는다. 이는 Plan의 전달·실패 조건과 일치한다. 이전처럼 슬롯이 바뀐 사실을 알고도 기존 버튼 실행으로 이어지는 경로는 없다. **직전 P1 종결.**
- `:15–27`과 README의 기존 주의사항을 확인했다. 색상 교환과 리셋은 같은 빨강/파랑에서 다른 결과로 구별하고, 빠른 마스크는 동일한 선택에서 켜짐과 꺼짐을 확인한다. 저장/내보내기는 이미 저장·내보내기 대상이 있는 폐기용 XCF/PNG를 사용하고 경로를 먼저 확인한다. 파일 선택기를 열고 취소하는 것이 성공이며 기존 파일 직접 쓰기나 옵션만 열린 경우를 성공으로 세지 않는다. 두 입력의 초기 상태를 복원하고 결과를 분리해 적으며 예기치 않은 저장은 반복하지 않는다. README의 포커스·텍스트 입력·`Ctrl+E` 주의와 0.1.0용 `docs/beta-test.md`를 대체하지 않았다. U3의 Windows 사용자 복사본, 설치 후 슬롯 보존 및 실제 GIMP 입력은 미관찰이다. 선행 33개 정상 사용자 보고는 이번 교체 증거가 아니다.

## 결정

**Disposition: `WU_TECHNICAL_PASS`.** 현행 후보의 Phase 04 대상에 차단 발견 사항은 없다. **다음 책임은 Main(Lead Engineer)**이 승인 Plan 및 Profile에 따라 식별된 후보에 대한 별도 Phase 05 최종 대상 관찰을 주관하는 것이다. 이 결정은 통합·베타 수용, 전달·공개 게시·푸시, Windows 설치, 버튼 배치 보존 또는 실기기 동작을 판단하거나 승인하지 않는다.

이번 감사는 읽기 전용 확인으로 끝났으며 할당된 `host:.work/gimp-workflow-actions/inspector/impl-v2/`를 생성하지 않았다. 잔류 실행 프로세스, 의존성 설치, 사용자 폴더 접근, Windows·장치 조작 또는 Git 변경은 없다. Main 소유 `host:.work/gimp-workflow-actions/lead-engineer/{implementation-v1,implementation-v2,reference}/`, 선행 `host:.work/gimp-basic-actions/lead-engineer/implementation-v1/`의 기준본, `host:.work/setup-gimp/project-foundation/initial-host/sdk/`의 Foundation 준비 SDK(개발 인계 자원)를 변경하지 않았다. Main은 정확한 후보·비교 근거를 보존하고 해당 감사·빌드·후속 관찰의 의존이 끝난 뒤에만 소유 범위의 자원을 정리한다.
