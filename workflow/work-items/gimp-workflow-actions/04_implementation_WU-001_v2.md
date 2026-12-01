# WU-01 — 후보 v2: 교체 안내 중단 조건

Main은 선행 `04_impl_audit_WU-001.md`의 P1에 대응하여 제품 `docs/update-test.md`만 보완했다. 해시 불일치·미확인이나 ZIP·기존 폴더·설치 위치 모호 시 교체하지 않는다. 교체 뒤 슬롯 누락·변경·모호 시 버튼 실행과 재배치를 중단하고 보고한다. 배치가 모두 유지될 때만 기존 버튼 하나를 실행하며, 기대 효과가 없으면 신규 시험으로 넘어가지 않는다. 문제가 생기면 이전 폴더만 복원하고 복원 대상이 모호하면 추가 변경을 하지 않는다.

`host:.work/gimp-workflow-actions/lead-engineer/implementation-v2/source/` 및 `source.sha256`(목록 해시 `7b963affe53dbd57200e8c8a34cce878e56fc459c5a3b7ff88e5cca2249530f9`)을 확인했다. 이전 목록 대비 안내 파일만 변경됐다. `implementation-v1/`의 전달 후보 ZIP(해시 `26f337436b964c8b1045d7c0dce05f77628c3150bdb8333d410798a1ebd89724`)은 변경하지 않았다. 안내는 ZIP 빌드 입력이 아니다. 따라서 `04_implementation_WU-001.md` 및 선행 감사의 동일 ZIP U1/U2 증거를 재사용한다. 아직 사용자 전달과 U3 실기기 검증은 실행하지 않았다.
