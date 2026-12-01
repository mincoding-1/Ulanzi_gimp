# WU-01 — 119개 통합판 구현 후보

Main 직접 구현. `02_plan_v2.md`, `03_step_WU-001.md`와 `03_validation_contract.md`, `03_step_audit_WU-001.md` 적용. 새 카탈로그 행·PNG 23개, 빌더·검사, 버전별 안내만 변경했다. 기존 액션·SDK·HTML/JS 및 기준 배포본은 유지했다. 새 즉시 편집 안내 3건을 매니페스트와 시험 안내에 추가했다.

- 후보: `host:.work/gimp-advanced-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.6.0-beta1.zip`, SHA-256 `651633cea485447ff6f0d442fad05a1eb398b7381851b08fecafbfdbff1c8703`. 동일 디렉터리 `source/` 및 `source.sha256`(목록 SHA-256 `05e0bc42292b241795e0c4db2696ccca11fb65093a534eed704adc479b02c07d`)을 제품 대응 파일과 대조했다.
- U1: 고정 SDK 및 소스/제품 각각에서 생성한 ZIP을 `check-zip.py`로 검사했다. 경로·내용 **131개 일치**(`files.log`). 0.5.0 기준본 대비 동일 제품·기존 96개 보존 및 정확히 23개 추가를 `check-update.py`로 확인했다. `new-icons.png`를 직접 열어 모든 신규 키 표기 및 고정 배율과 키를 시각 확인했다. 아이콘의 ZIP 파일 동일성은 `files.log`와 재생성 비교에 근거한다.
- U2: 안전 추출본을 `/home/ubuntu/.local/bin/node scripts/test-plugin.mjs`로 검사했다. 실제 포함 SDK의 119개 독립 기대값, 같은 액션의 두 슬롯 각 1회, 비실행·미등록·연결 불가·복구 무전송과 복구 후 새 실행, 매니페스트 주의 문구 4개(기존 1·신규 3)를 확인했다. Studio와 Windows에서 키를 실제 생성하거나 해석한 관찰은 아니다.
- U3 준비: `product:docs/advanced-catalog-test.md`에서 첫 시험 전 폐기용 자료와 경고, 복사/원복 중단 조건, 슬롯 일치 및 기존 버튼의 양성 결과, 신규 23개 각각의 판정 절차를 안내한다. Windows·D200H·`mstsc` 실기기와 ZIP 전달은 미실행.
- Main 소유 후보와 스냅샷·파일 로그·시각 검증 근거, 이전 ZIP·고정 SDK와 GIMP 원문은 후속 관찰까지 보존한다. 중복 ZIP·추출본은 근거 보존 및 의존 종료 후 정리한다. 잔류 프로세스·커밋·푸시·공개 게시 없음.
