# Ulanzi_gimp — 아키텍처 가이드

대상 경로는 D200H → Windows 11의 UlanziStudio 3.4.16 → 포커스된 `mstsc` 세션 → 서버 GIMP 3.2.2다. Deck 이벤트는 Windows의 Studio에서 처리하고, 원격 키 전달은 기존 `mstsc` 경로에 맡긴다. 별도 서버나 GIMP 측 구성 요소는 첫 범위에 없다.

초기 실험은 공식 HTML SDK의 버튼 이벤트에서 Studio의 단축키 API를 호출한다. 같은 GIMP 포커스 조건에서 물리 키보드와 D200H를 비교한다. 이 실험은 구현 방식의 검증이며, Studio 호환성과 원격 입력 전달은 관찰 전까지 미확인이다.
