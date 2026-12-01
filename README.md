# Ulanzi_gimp

Windows PC의 Ulanzi Deck D200H에서 `mstsc`를 통해 Linux 개발 서버의 GIMP 편집 작업을 돕는 UlanziStudio 플러그인입니다. Studio의 **Ulanzi_gimp** 카테고리에서 기본 단축키 액션을 찾아 원하는 버튼에 배치합니다. 제품 후보는 GIMP 3.2.2 기본 키 기준이며, 최종 패키지의 실기기 검증은 별도로 진행합니다.

- [개발 환경 및 실기기 검증 경로](AGENTS.md)
- [패키지 만들기 및 검사](docs/build.md)
- [0.6.0 통합판 교체·복구·실기기 확인](docs/advanced-catalog-test.md)
- [0.5.0 통합판 교체·복구·실기기 확인](docs/retouch-navigation-test.md)
- [0.4.0 통합판 교체·복구·실기기 확인](docs/compositing-catalog-test.md)
- [0.3.0 통합판 교체·복구·실기기 확인](docs/editing-catalog-test.md)
- [0.2.0 통합판 교체·복구·실기기 확인](docs/update-test.md)

## 버튼을 누르기 전에

- Windows에서 `mstsc` 창을 활성화하고, 원격 GIMP에서 **캔버스에 포커스가 있는지** 확인하세요. 플러그인은 GIMP 포커스를 감지하지 못하며 단축키는 현재 입력을 받는 창에 전달됩니다.
- GIMP의 텍스트 도구로 입력 중이거나 파일 이름·검색 칸을 편집하는 중에는 Deck 버튼을 사용하지 마세요. 특히 한 글자 단축키가 입력란에 그대로 들어갈 수 있습니다.
- **파일 · 내보내기**(`Ctrl+E`)는 GIMP에 기존 내보내기 대상이 있으면 그 대상으로 바로 다시 내보낼 수 있습니다. 다른 파일을 지정하려면 GIMP에서 **다른 이름으로 내보내기**를 사용하세요. 저장·내보내기를 시험할 때는 실제 작업물 대신 폐기 가능한 이미지와 테스트 폴더를 사용하세요.
