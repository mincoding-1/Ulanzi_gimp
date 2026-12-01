# Main 기록 — WU-01 설계 v1 검토 반환

Inspector는 `03_step_WU-01.md`와 `03_validation_contract.md`에 대해 `STEP_DESIGN_NON_ACCEPTANCE`를 반환했다. 발행 경로의 WU 번호가 두 자리였으므로 `INSPECTOR_DECISION_PUBLICATION_PATH_REFUSED`였고 공식 Decision은 없다. 발행을 재시도하지 않았다. Inspector는 감사용 파일이나 프로세스를 만들지 않았다고 보고했다.

고정 SDK의 `setactive`는 별도 이벤트이고 전송 전에 소켓 OPEN 여부를 검사하지 않는다. 활성화 때의 핫키 무전송, 비연결 때 SDK 핫키 호출·소켓 요청·예외 여부, 재연결 후 유예 전송 부재를 서로 분리해 검사하는 조건이 필요했다. C1의 재현성과 C3의 양성 결과 기준에는 별도 지적이 없었다. GIMP 3.2.2 기본 키는 소스와 대조됐고 실기기 증거는 데모 `M`에 한정된다.

기존 Step과 계약 바이트는 보존한다. 보완은 `03_validation_contract_WU-001_v2.md`에 둔다. `WU-001`은 발행용 세 자리 표기이며 승인된 Plan의 WU-01과 같은 단위다.
