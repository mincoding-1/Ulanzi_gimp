# Validator 관찰 — 0.5.0-beta1 최종 ZIP

## 관찰 대상

- Phase 05, WU-01(WU-001), Main 요청 `05_request.md:7–27`의 단일 Bash 블록. 지정 cwd: `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`.
- 승인 근거: `02_plan.md` v1 U1/U2, `_pipeline_state.json`, `02_plan_review.md`, `03_step_WU-001.md`, 기본 검증 계약과 v2/v3 보완, `04_implementation_WU-001_v3.md`, `04_impl_audit_WU-001_attempt-003.md`, 제품 AGENTS·기준 문서·`docs/build.md`. 적용 절차: 활성 Coding OpenCode Profile 및 Manual55.
- Main 지정 후보: `host:.work/gimp-retouch-navigation/lead-engineer/implementation-v2/Ulanzi_gimp-0.5.0-beta1.zip`, 기대 SHA-256 `84d5109af2ce0686854945362c46a261f4e740e8f0445eb1603ad3cda8506272`. 지정 소스: 같은 Main 경로의 `implementation-v3/source/` 및 `implementation-v3/source.sha256`, 목록 기대 SHA-256 `d5a8e4b16a6f8bfe6ae4b86cd58b7c3d3abda72139cb268ec3e261d0c97fc83b`.
- Main 지정 기준 ZIP: `host:.work/gimp-compositing-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.4.0-beta1.zip`, 기대 SHA-256 `0f660bcd874ad51079fc074ded2b706db3a858af9ac542831dcf1d4427999688`. 지정 SDK: `host:.work/setup-gimp/project-foundation/initial-host/sdk/common-html`, 가이드의 고정 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`. 지정 런타임: `/usr/bin/python3`, `/home/ubuntu/.local/bin/node`. 이 항목들은 요청/가이드의 식별값이며 명령으로 재확인한 값이 아니다.

## 미실행 및 원시 근거

| 요청 항목 | 실행 | 시작·종료 / 종료 상태 | 직접 관찰 및 한계 |
|---|---|---|---|
| `05_request.md:7–27` 전체 | 미실행 | 시작·종료 시각, 경과, 종료 코드·시그널 모두 해당 없음 | 명령 stdout/stderr 없음. 아래의 재감사 기록과 목록을 읽는 중 동일 v3 파일의 식별값 충돌을 확인했다. U1/U2에 대한 이번 실행 관찰은 없다. |

`04_impl_audit_WU-001_attempt-003.md:9`는 v2→v3의 유일한 변경인 `docs/retouch-navigation-test.md`의 SHA-256을 `74c96aa26419171291afe5004c0f6a7064ddf5b623226dd471d201c062fb4`로 기록한다(16진수 61자리). 동일 파일에 대해 Main 지정 `host:.work/gimp-retouch-navigation/lead-engineer/implementation-v3/source.sha256:3`은 `74c96aa26419171291afe5004c0f6a65b7064ddf5b623226dd471d201c062fb4`를 기록한다(64자리). 실제 파일 바이트의 해시를 산출한 결과가 아니라 기록 간 불일치다. ZIP 자체의 불일치나 구현 결함을 관찰한 것은 아니다. 정확한 생산·감사 대상의 대응 근거가 필요하므로 명령을 실행하기 전에 Main에 반환한다.

요청 실행 완결성: `incomplete` (0/1). 대체 또는 재시도 없음. Main 제공 효과 발생 기록: 현 후보 베타 전달 `NOT_ATTEMPTED` (`05_request.md:3`), 독립 확인 또는 효과 실행 없음. Windows, Studio, D200H, 실제 슬롯, RDP/GIMP 효과 및 사용자 폴더는 범위 밖이며 접근하지 않았다.

## 실행 범위 및 잔류 자원

- 읽기 전용으로 입력 경로와 기록을 확인하고 새 Work 보고서만 작성했다. `host:.work/gimp-retouch-navigation/validator/integration-v1/` 및 상위 validator 디렉터리를 만들지 않았고, 생성한 실행 스크래치나 관찰 프로세스가 없어 정리할 항목이 없다.
- 지정 후보·소스 및 선행 기준 ZIP은 Main 관리 자원으로 그대로 남는다. 고정 SDK 작업 사본은 Foundation에서 Main으로 인계한 자원이다(제품 `AGENTS.md:15`). 선행 Inspector `impl-v1/`, `impl-v2/` 근거는 Inspector 소유이며 변경하지 않았다. 각 소유자는 후속 관찰·회귀·근거 참조 의무가 끝나고 필요한 근거가 보존된 뒤에만 소유 범위에서 정리할 수 있다. 이 보고서는 지정 Work 경로에 불변 기록으로 남긴다.
