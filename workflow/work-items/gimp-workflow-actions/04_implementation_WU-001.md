# WU-01 — 통합 업데이트 구현 후보 v1

Main(Lead Engineer) 직접 구현. 승인 근거: `02_plan.md` v1, `03_step_WU-001.md`, `03_validation_contract_WU-001_v2.md`, `03_step_audit_WU-001_attempt-002.md`. 설계 의미 변경 없음.

- `catalog/actions.json` 뒤에 새 키 5개와 각 PNG를 추가했다. 기존 WebView/SDK 및 이벤트 전송 코드는 변경하지 않았다. 기존 빌더와 SDK 모의 검사를 38개까지 확장하고 `scripts/check-update.py`를 추가했다. `docs/update-test.md`는 교체·복구와 구별력 있는 5개 시험 조건을 안내한다. 기존 0.1.0 시험 문서는 유지한다.
- 고정 후보 ZIP `host:.work/gimp-workflow-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.2.0-beta1.zip`, SHA-256 `26f337436b964c8b1045d7c0dce05f77628c3150bdb8333d410798a1ebd89724`. `source/` 및 `source.sha256`(목록 SHA-256 `d494b328344bf768043f229cb6fe702e6567358941c3c3be99e34a695e4a86a5`)은 제품 구현·검사·안내 스냅샷이고 현재 워킹 트리와 대조했다. 커밋 없음.
- U1: `docs/build.md` 명령대로 `/usr/bin/python3`와 고정 SDK 객체로 스냅샷의 후보 및 제품 트리의 재생성 ZIP을 빌드했다. `check-zip.py`가 경로·바이트 **50개 일치**를 관찰했다(`implementation-v1/files.log`). `/usr/bin/python3 scripts/check-update.py <기록 해시와 일치하는 0.1.0 beta1> <후보>`에서 동일 패키지·플러그인 ID와 기존 33개 액션 객체·카탈로그 행·리소스·런타임을 확인했고 새 항목은 지정 5개뿐이었다.
- U2: `/home/ubuntu/.local/bin/node scripts/test-plugin.mjs <후보 추출 폴더>`에서 포함 SDK의 38개 각각 정확히 1회 요청, 미등록·비실행·연결 이상·복구 중 무전송과 다음 정상 실행 1회를 확인했다. 이 검사는 Windows 키·Studio 동작을 입증하지 않는다.
- U3: 실기기 설치, 기존 배치 유지 및 키 전송 미실행. ZIP을 사용자 다운로드 위치에 아직 쓰지 않았다. GitHub 게시·푸시 없음.
- Main 소유 `implementation-v1/` 후보·스냅샷·해시·로컬 검사 출력, 기준본, GIMP 원문 참조, 고정 SDK는 독립 감사와 최종 관찰에 쓴다. 추출·재생성 중복은 필요한 근거 보존 및 후속 의존 종료 이후 정리한다. 실행 프로세스 없음.
