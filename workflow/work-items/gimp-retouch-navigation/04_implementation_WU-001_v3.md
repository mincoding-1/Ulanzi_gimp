# WU-01 — 후보 v3: 기존 버튼 시험 중단 조건

Main은 `04_impl_audit_WU-001_attempt-002.md` P1에 따라 `product:docs/retouch-navigation-test.md` 4단계만 수정했다. 브러시에서 이동으로 바뀌고 다른 예상 밖 효과가 없어야 통과한다. 이동이 선택되더라도 예기치 않은 효과가 생기면 추가 버튼 실행·재배치·신규 시험을 모두 중단하고 시작 상태 및 결과를 알린다. 같은 입력을 반복하지 않는다.

`host:.work/gimp-retouch-navigation/lead-engineer/implementation-v3/source/`와 `source.sha256`(목록 SHA-256 `d5a8e4b16a6f8bfe6ae4b86cd58b7c3d3abda72139cb268ec3e261d0c97fc83b`)을 제품 대응 파일과 대조했다. v2 대비 변경은 안내 한 파일이고 ZIP 입력은 불변이다. 동일 최종 ZIP은 `implementation-v2/Ulanzi_gimp-0.5.0-beta1.zip`, SHA-256 `84d5109af2ce0686854945362c46a261f4e740e8f0445eb1603ad3cda8506272`. 선행 동일 ZIP의 U1/U2 및 추출 아이콘 관찰을 재사용한다. 전달, Windows 설치 및 실기기는 수행하지 않았다.
