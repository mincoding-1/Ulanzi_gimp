# WU-01 — 후보 v2: 병합 설정 보존

Main이 `04_impl_audit_WU-001.md` P1을 반영해 `product:docs/advanced-catalog-test.md`의 병합 행만 수정했다. ‘보이지 않는 레이어 버리기’가 원래부터 꺼진 경우에만 다른 옵션도 바꾸지 않고 사용자 확정을 시험한다. 켜져 있거나 불명확하면 설정을 건드리지 않고 취소하며 병합 결과는 미확인으로 기록한다. 확정 전 레이어 상태와 이후 숨김 레이어 보존 판정은 유지한다.

`host:.work/gimp-advanced-catalog/lead-engineer/implementation-v2/source/` 및 `source.sha256`(목록 SHA-256 `6241ca0480eb7c552eb0af22f3d3293e200075a7fc483b710a1a5ec413ac7c05`)을 제품 대응 파일과 대조했다. v1 목록과의 차이는 안내 한 파일뿐이다. 안내는 빌드 입력이 아니며 `implementation-v1/Ulanzi_gimp-0.6.0-beta1.zip`의 SHA-256 `651633cea485447ff6f0d442fad05a1eb398b7381851b08fecafbfdbff1c8703`는 불변이다. 선행 감사의 U1/U2 개발 관찰을 재사용한다. 전달·Windows 설치·실기기는 미실행이다.
