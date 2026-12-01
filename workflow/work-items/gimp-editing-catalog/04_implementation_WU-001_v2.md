# WU-01 — 후보 v2: 교체 뒤 기존 버튼 검증 안내

Main은 `04_impl_audit_WU-001.md`의 C3 지적에 대응하여 제품 `docs/editing-catalog-test.md`만 수정했다. 첫 기존 버튼 시험도 폐기용 이미지와 원격 GIMP 캔버스 포커스를 요구한다. 이동은 브러시 도구에서 시작해 이동 도구로 실제 바뀔 때만 통과하며 무반응·이미 선택은 제외한다. 이미지에는 그리거나 드래그하지 않는다. 회신은 실제 설치 위치와 교체 전후 원본 슬롯–액션 기록, 기존 버튼 시작 상태·결과, 신규 입력별 결과를 요구한다.

`host:.work/gimp-editing-catalog/lead-engineer/implementation-v2/source/`와 `source.sha256`(목록 SHA-256 `ade1f2c2b0a007dc849ba268734a66b097d66d696f155be28c047c296fb1c3ac`)를 보존했다. 목록 대조 결과 안내만 변경됐다. `implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip`의 SHA-256 `ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23`는 동일하며 안내는 ZIP 빌드 입력이 아니다. 동일 C1/C2 관찰은 `04_implementation_WU-001.md`와 감사 기록을 재사용한다. ZIP 전달·Windows·실기기 효과는 미실행이다.
