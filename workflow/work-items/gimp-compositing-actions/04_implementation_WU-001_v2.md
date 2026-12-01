# WU-01 — 구현 후보 v2: 붙여넣기 대조 안내

Main은 `04_impl_audit_WU-001.md`의 P1에 대응해 `product:docs/compositing-catalog-test.md`의 제자리에 붙여넣기 행만 수정했다. 일반/키보드/Deck 3회는 같은 클립, 문서·활성 레이어, 선택 없음과 같은 뷰포트에서 시작한다. 양성은 일반 붙여넣기가 원본 좌표와 다른 상태에서 두 입력이 각각 원본 좌표를 복원하는 경우뿐이다. 시작 상태 복원이 불명확하거나 뜻밖의 결과면 중단한다. 다른 조건이 필요하면 셋의 대조를 한 세트로 다시 정의한다.

`host:.work/gimp-compositing-actions/lead-engineer/implementation-v2/source/`와 `source.sha256`(목록 해시 `41a61845a5bba2b56a216102d6ddd0a064b0c02598ac53d5f1e1a9f5cb327a0d`)에 보존했다. 작업 트리와 v2를 대조했고 v1/v2 목록의 바이트 차이는 안내 한 파일에만 있다. 안내는 패키지 입력이 아니며 후보 ZIP `implementation-v1/Ulanzi_gimp-0.4.0-beta1.zip`의 해시 `0f660bcd874ad51079fc074ded2b706db3a858af9ac542831dcf1d4427999688`는 불변이다. `04_implementation_WU-001.md` 및 선행 독립 감사의 U1/U2 증거를 같은 실행 대상에 재사용한다. 아직 전달·Windows 설치·실기기 효과 없음.
