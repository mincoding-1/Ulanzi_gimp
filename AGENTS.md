# Ulanzi_gimp — 개발 안내

- 워크플로 호스트와 OpenCode 시작 위치: `/home/ubuntu/dev/Ulanzi_Plugins/gimp`. 활성 Profile: 호스트 기준 `docs/AI_coding_profiles/Coding_OpenCode_Profile.md`.
- 확인한 독립 제품 Git 루트 및 제품 명령 기본 작업 디렉터리: `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`. Work 루트는 제품 기준 `workflow/work-items/`; 실행용 임시 자료는 호스트 `.work/`에 둔다.
- 제품 범위 승인과 기준 문서의 읽는 순서는 [제품 기준](docs/project/Architecture/README.md)에서 확인한다.
- `origin`: `https://github.com/mincoding-1/Ulanzi_gimp`로 설정했다. 이 호스트의 기존 Git URL 재작성에 따라 실제 조회 대상은 `git@github-coding:mincoding-1/Ulanzi_gimp`였다. 조회 시 ref가 없었으며, 로컬 `main`은 초기 커밋 전이다. 커밋과 푸시는 하지 않았고, 푸시 권한도 승인되지 않았다.
- 사용자 자료는 지정된 파일만 `/home/ubuntu/사진`, `/home/ubuntu/비디오`, `/home/ubuntu/문서`, `/home/ubuntu/음악`, `/home/ubuntu/다운로드`에서 읽는다. 이 경로들은 서버에서 확인했다.

## 개발 및 검증

- 대상은 Windows 11의 UlanziStudio 3.4.16과 D200H(사용자 확인), `mstsc` 원격 세션의 서버 GIMP 3.2.2(`/usr/bin/gimp --version`으로 확인)다. Windows에서 Studio 실행이나 실기기 입력 전달은 아직 확인하지 않았다.
- 공식 SDK의 HTML/JavaScript 개발 경로를 준비했다. 제품 자체의 런타임 패키지나 Python venv는 추가하지 않았다. Linux의 Node.js는 공식 시뮬레이터용이다.
- 호스트 기준 `.work/setup-gimp/project-foundation/initial-host/sdk`에 [공식 SDK](https://github.com/UlanziTechnology/UlanziDeckPlugin-SDK) `550ab80c69285ecf259bd494a7fff767c14f0c0f` 및 `common-html` `79de0b0b087546e684afd23f97223f7a7bc392da`를 준비했다. SDK는 참조용으로 제품 Git에 포함하지 않았다. 공식 README에 적힌 호환 Studio 버전은 3.0.11로, 사용자 버전 3.4.16과의 호환성은 실기로 확인해야 한다.
- 시뮬레이터 명령은 위 SDK의 `UlanziDeckSimulator/`에서 실행한다. 관찰한 런타임은 `/home/ubuntu/.local/bin/node` 24.21.0, `/home/ubuntu/.local/bin/npm` 11.19.0이다. `package.json`과 `package-lock.json`을 사용해 `/home/ubuntu/.local/bin/npm ci --ignore-scripts --no-audit --no-fund`를 실행했다. `/home/ubuntu/.local/bin/node app.js`로 기동한다. 서버가 `127.0.0.1:39069`에만 바인딩되도록 SDK 작업 사본의 `app.js` 한 줄을 수정했다. HTTP 200 및 WebSocket 연결을 확인한 뒤 종료했다. 시뮬레이터는 실제 `mstsc` 키 전달을 검증하지 않는다.
- SDK 작업 사본과 시뮬레이터 설치 및 로그는 첫 제품 검증을 위한 로컬 자원이다. Foundation에서 Main으로 인계하며, 유지할 SDK 파일과 재현 절차를 제품에서 확정하고 필요한 증거를 보존한 후 이 작업 사본을 정리할 수 있다.
