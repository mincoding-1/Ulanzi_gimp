# Phase 05 — Main 통합 결정

Main은 `02_plan.md` v1, `04_impl_audit_WU-001_attempt-002.md` 및 `05_validator_observation.md`를 동일 최종 ZIP `Ulanzi_gimp-0.3.0-beta1.zip`(SHA-256 `ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23`)에 적용했다. Validator는 정해진 요청을 한 번 실행했고 종료 0, 불일치 보고 없음이다. 이번 Validator 산출물 디렉터리는 반환에 따라 정리됐다.

- C1: 고정 소스 및 SDK 재생성 ZIP과 후보의 내부 경로와 내용 58개가 일치했다. 해시 일치 기준판 대비 제품 ID·기존 38개 액션과 리소스·런타임이 유지되고 신규 8개만 포함됨을 확인했다.
- C2: 해당 추출본과 포함 SDK의 46개 매핑, 비실행과 연결 상태 사례를 관찰했다. 실제 Windows 키 해석은 포함하지 않는다.
- C3: Windows 교체·버튼 배치·신규 키 효과는 아직 관찰하지 않았다.

**결정:** C1/C2 통합 수용 및 승인 범위로 Phase 06 진행. 동일 ZIP만 전달하며 출시·C3 수용은 아니다.
