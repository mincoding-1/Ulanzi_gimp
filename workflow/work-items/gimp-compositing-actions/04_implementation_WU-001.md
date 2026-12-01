# WU-01 — 70개 통합판 구현 후보 v1

Main(Lead Engineer) 직접 구현. `02_plan_v5.md`, `03_step_WU-001_v2.md`, `03_validation_contract_WU-001_v2.md`, `03_step_audit_WU-001_attempt-002.md` 적용. 기존 46개·이전 ZIP은 바꾸지 않았다. 카탈로그·PNG에 24개 추가, 빌더·검사 확장, 지우기 Tooltip 및 교체/복구/실기기 안내만 변경했다. WebView·SDK와 효과 경계는 그대로다.

- 후보: `host:.work/gimp-compositing-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.4.0-beta1.zip`, SHA-256 `0f660bcd874ad51079fc074ded2b706db3a858af9ac542831dcf1d4427999688`. 같은 디렉터리 `source/`, `source.sha256` 목록(해시 `388b3cbf22b63ace89b729ca4b4d542f36722ae655c5abcf9274f4411f8cb6e6`)으로 최종 소스 식별, 제품 대응 파일과 확인.
- U1: `docs/build.md`의 고정 SDK·Python으로 스냅샷과 제품 트리에서 두 ZIP을 생성. `scripts/check-zip.py`가 내부 82개 파일 경로·내용 일치 확인(`implementation-v1/files.log`). `scripts/check-update.py`가 해시가 맞는 0.3.0 대비 동일 제품 식별자, 기존 46개 액션 객체·카탈로그·리소스·런타임 및 정확히 24개 추가 확인. 추출본 검사에서 지우기 Tooltip의 정확한 경고 확인.
- U2: 같은 ZIP의 안전 추출본을 `/home/ubuntu/.local/bin/node scripts/test-plugin.mjs`로 검사했다. 실제 SDK 로드 및 계측에서 70개 정확한 매핑, 두 슬롯 독립 실행, 비실행·미등록·연결 불가 시 무요청, 복구 시 과거 무요청·새 실행 1회 확인. Studio/RDP의 실제 키 처리는 확인하지 않았다.
- U3 준비: `product:docs/compositing-catalog-test.md`에 첫 시험 전 폐기용 데이터, 클립보드 덮어쓰기, 선택 없을 때 전체 픽셀 영향, GUI 경고·복구, 안전 중단, 기존 슬롯 테스트, 신규별 양성 결과를 담았다. 전달 및 Windows·D200H·원격 GIMP 실제 실행은 아직 하지 않았다.
- Main 소유 후보, 스냅샷, 비교 ZIP, 테스트 추출본·출력 및 선행 기준과 SDK는 후속 감사/관찰에 필요하다. 원시 증거를 보존하고 더 이상 사용하지 않을 때 중복 자료 정리. 실행 프로세스 없음, Git 커밋·푸시·공개 게시 없음.
