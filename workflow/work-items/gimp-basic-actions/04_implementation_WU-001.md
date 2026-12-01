# WU-01 — 구현 후보 v1

작성자·직접 구현: Main(Lead Engineer). 근거: `03_step_WU-01.md`, `03_validation_contract_WU-001_v2.md`, `03_step_audit_WU-001_attempt-002.md`. 디자인 의미 변경 없음.

- 제품 후보: `catalog/actions.json`, `plugin/`, `resources/`, `scripts/`, 재현 안내 `docs/build.md`. 색상으로 분류하고 개별 키 조합을 PNG에 표시했다. 실험 플러그인과 다른 ID를 쓰며 기존 설정을 편집하지 않는다.
- ZIP: `host:.work/gimp-basic-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.1.0-beta1.zip`, SHA-256 `094432e797bba9bcb3435e6234716733cb5b550276e35349db8b067df649425b`. 동일 디렉터리 `source/`는 실제 패키지 소스의 검사용 스냅샷이고, `source.sha256` 목록의 SHA-256은 `4f75d8bbcc428bc77b48d724e3b08cfd70717fe44ee713164bc79ecf3f806107`다. Git 커밋은 없고 이 식별자로 후보를 고정한다.
- C1: 그 스냅샷으로 후보를 만들고 제품 루트 소스에서 별도 ZIP을 만들어 `scripts/check-zip.py`로 비교했다. 내부 경로와 바이트가 **45개 모두 일치**했고 해당 후보를 검사 경로에 풀었다. 내부 해시는 `host:.work/gimp-basic-actions/lead-engineer/implementation-v1/files.log`.
- C2: 해당 최종 후보 추출본에 `/home/ubuntu/.local/bin/node scripts/test-plugin.mjs "$RUN/extracted/com.ulanzi.ulanzigimp.ulanziPlugin"`를 실행했다. 33개 요청 각 1회, 이동 키 서로 다른 슬롯 각 1회, 등록/키다운·업/활성·비활성/외부·미등록 UUID는 0회, 열린 연결 전·연결 종료 시 예외/호출/전송 없음, 연결 복구 시 미전송, 새 입력 1회를 확인했다. 테스트는 내장 SDK를 실제로 읽으나 WebSocket·브라우저 주변 환경은 모의한다.
- C3: 미실행(Phase 06). Studio 목록 및 키 입력·`mstsc` 작동은 이 보고가 확인하지 않는다. 신규 ZIP은 아직 사용자 다운로드 경로에 쓰지 않았다.
- 보존: 위 경로의 후보 ZIP·소스·해시는 Main이 다음 독립 검토와 Phase 05에 제공한다. `regenerated.zip`과 `extracted/`는 이 검토에서 필요할 때만 유지하고, 최종 관찰 후 파일 대응 증거를 보존한 뒤 정리한다. 실행 서버나 열린 테스트 프로세스 없음.
