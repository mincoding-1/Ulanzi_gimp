# WU-01 — 96개 통합판 구현 후보 v1

Main 직접 구현. 승인 `02_plan.md`, `03_step_WU-001.md`, 기본 계약과 창 맞춤 v2/v3, `03_step_audit_WU-001_attempt-003.md`를 적용했다. `catalog/actions.json`과 신규 PNG 26개, 빌더·비교/추출 검사와 버전별 안내만 바뀌었다. 기존 SDK·런타임·기준 ZIP은 그대로다.

- 최초 빌드는 기존 식별자 검사에서 `transform-3d`의 숫자·문자 혼합 접미사를 거부해 ZIP을 만들기 전에 중단했다. 공개 ID를 바꾸지 않고 빌더의 하이픈 뒤 세그먼트에 영소문자·숫자 혼합을 허용했다. 기대 ID 96개 및 기존·신규 식별자 비교 검사로 재검증했다. 설계 의미 변경은 없다.
- 최종 후보 `host:.work/gimp-retouch-navigation/lead-engineer/implementation-v1/Ulanzi_gimp-0.5.0-beta1.zip`, SHA-256 `9f2009d2981a5659dc80b7c84b765279334c0c0156351c7a72e0a567a2135f92`. 같은 디렉터리 `source/`와 `source.sha256`(목록 SHA-256 `156ca9732f1a0258d79261471f09ea97082c4a0bf937b6a7485f72a9a45c9608`)을 제품 대응 파일과 대조했다.
- U1: 제품 안내의 Python·고정 SDK로 후보와 재생성본 생성, `check-zip.py`에서 안전한 내부 경로·바이트 108개 일치(`files.log`). `check-update.py`가 해시 일치 0.4.0 대비 동일 제품 식별자·기존 70개 등록·카탈로그·자산·런타임 및 승인 26개만 추가를 확인했다. 패키지 검사로 지우기 경고도 보존 확인.
- U2: 최종 추출본에 `/home/ubuntu/.local/bin/node scripts/test-plugin.mjs` 실행. 실제 포함 SDK에서 96개 매핑 및 두 슬롯, 비실행·미등록·연결 부재와 복구 시 무요청, 복구 뒤 새 실행 1회 확인. Studio/RDP의 키 해석은 관찰하지 않았다.
- U3 준비: `product:docs/retouch-navigation-test.md`의 교체·복구, 원본 슬롯 기록, 기존 양성 실행, 제품 주의사항, 신규 26개의 결과, 강제 이력의 일반 대조 및 창 맞춤 옵션/최종 화면 확인을 적용한다. 실제 Windows 설치·배치 및 실기기 효과·전달은 수행하지 않았다.
- Main은 후보·스냅샷·해시·검사 로그, 기준 ZIP, 고정 SDK와 GIMP 원문을 후속 검토/관찰에 보존한다. 재생성·추출 중복은 증거 보존과 의존 종료 뒤 정리한다. 남은 실행 프로세스 없음, Git 커밋·푸시·공개 게시 없음.
