# WU-01 — 구현 후보 v1

Main 직접 제작. 근거 `02_plan.md`, `03_step_WU-001.md`, `03_validation_contract_WU-001_v2.md`(유지된 원본 항목 포함), `03_step_audit_WU-001_attempt-002.md`. 직접 변경은 카탈로그 신규 8개, 신규 PNG 8개, 빌더·호환성/실행 검사 및 교체·안전·실기기 안내에 한정했다. 기존 HTML/실행 코드·SDK와 기존 38개 설정은 그대로다. Git 커밋 없음.

- ZIP `host:.work/gimp-editing-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip`, SHA-256 `ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23`. 같은 디렉터리의 고정 `source/`와 `source.sha256`(목록 해시 `164f1f765394bf6a93bef9108f03e68b85a8b27f48479478f4524588feb0fbff`). 현재 제품 소스의 대응 파일과 목록을 확인했다.
- C1: 제품 `docs/build.md`의 `/usr/bin/python3`와 고정 SDK로 후보와 별도 ZIP을 생성·대조했다. 58개 내부 파일 경로·내용 모두 일치(`files.log`). `scripts/check-update.py`가 해시 일치 0.2.0 기준본 대비 동일 제품 폴더/UUID·기존 38개 객체와 카탈로그 행, 기존 리소스/런타임, 승인 8개만 추가를 관찰했다.
- C2: `/home/ubuntu/.local/bin/node scripts/test-plugin.mjs <후보 추출 폴더>`에서 실제 포함 SDK를 사용해 46개 매핑, 같은 액션의 두 슬롯, 무관·비실행 이벤트 및 열리지 않거나 끊긴 상태, 복구 시 미전송과 복구 뒤 새 실행 동작을 모의 WebSocket에서 검사했다. Windows 문자열 해석과 실제 기능 결과는 입증하지 않는다.
- C3 준비: 제품 `docs/editing-catalog-test.md`에 해시/대상 불명이면 중단, 슬롯이 다르거나 확인 못하면 누르거나 재배치하지 않고 중단, 기존 무해한 실행 결과가 실패하면 신규 시험 중단, 안전한 복구와 후보별 양성 검증을 넣었다. Windows 설치·실기기 검증·전달은 수행하지 않았다.
- Main 소유 후보 ZIP·소스·검사 출력 및 이전 기준 ZIP·SDK는 WU 독립 감사와 후속 관찰용으로 보존한다. 중복 추출/재생성은 근거를 보존하고 의존이 끝난 후 정리한다. 실행 중인 프로세스나 서비스 없음.
