# Validator 관찰 — 05_request.md / beta1 최종 ZIP

## 관찰 세트 식별

- Phase 05, `gimp-basic-actions`, WU-01(발행 표기 WU-001). Main 요청: [05_request.md](05_request.md), C1/C2.
- 근거: [02_plan.md](02_plan.md) v2와 [_pipeline_state.json](_pipeline_state.json)의 2026-11-29 사용자 승인 기록, [C1 검증 계약](03_validation_contract.md), [C2 검증 계약 v2](03_validation_contract_WU-001_v2.md), [WU 재감사](04_impl_audit_WU-001_attempt-002.md). 실행 환경: 제품 `AGENTS.md`와 `docs/build.md`.
- 후보: `host:.work/gimp-basic-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.1.0-beta1.zip`, SHA-256 `094432e797bba9bcb3435e6234716733cb5b550276e35349db8b067df649425b`. 같은 디렉터리의 `source.sha256` SHA-256 `4f75d8bbcc428bc77b48d724e3b08cfd70717fe44ee713164bc79ecf3f806107`로 제품 cwd와 보존 `source/` 양쪽의 명세에 열거된 40개 파일을 대조했다. 이 명세는 전체 저장소나 README의 동일성을 검사하지 않는다.
- 대상: 해당 ZIP의 Linux 로컬 검사 및 그 추출본의 계측 WebSocket 실행. 제품 cwd `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`; 재생성은 보존 `source/`에서 `/usr/bin/python3`, 비교는 제품 cwd에서 같은 Python, 추출본 검사는 `/home/ubuntu/.local/bin/node`를 사용했다. 빌더가 읽는 SDK 입력은 아래 `S` 로컬 Git 경로의 `79de0b0b087546e684afd23f97223f7a7bc392da` 객체다(`build-plugin.py`).

## 실행

| 요청 항목 | 명령 | 실행 | 시작/종료(UTC) | 종료 | 원시 결과 |
|---|---|---|---|---|---|
| C1/C2 | 아래 단일 Bash 블록 그대로 | 제품 cwd에서 1회 | 시작 직전 2026-11-29T11:14:14.443Z / 반환 직후 2026-11-29T11:14:25.158Z (도구 호출 경계, 프로세스 자체 시각은 미계측) | 정상 반환, 종료 코드 0 (`set -e` 블록의 마지막 Node 명령이 완료 메시지를 출력했고 도구가 오류 없이 반환; 별도 단계별 종료 코드 출력은 없음) | 아래 원시 출력 |

```bash
set -eu
H=/home/ubuntu/dev/Ulanzi_Plugins/gimp
R="$H/.work/gimp-basic-actions/lead-engineer/implementation-v1"
O="$H/.work/gimp-basic-actions/validator/integration-v1"
S="$H/.work/setup-gimp/project-foundation/initial-host/sdk/common-html"
Z="$R/Ulanzi_gimp-0.1.0-beta1.zip"
printf '%s  %s\n' 094432e797bba9bcb3435e6234716733cb5b550276e35349db8b067df649425b "$Z" | sha256sum -c -
printf '%s  %s\n' 4f75d8bbcc428bc77b48d724e3b08cfd70717fe44ee713164bc79ecf3f806107 "$R/source.sha256" | sha256sum -c -
sha256sum --quiet -c "$R/source.sha256"
(cd "$R/source" && sha256sum --quiet -c "$R/source.sha256")
mkdir -p "$(dirname "$O")"
mkdir "$O"
(cd "$R/source" && /usr/bin/python3 scripts/build-plugin.py --sdk "$S" --output "$O/regenerated.zip")
/usr/bin/python3 scripts/check-zip.py "$Z" "$O/regenerated.zip" "$O/extracted"
/home/ubuntu/.local/bin/node scripts/test-plugin.mjs "$O/extracted/com.ulanzi.ulanzigimp.ulanziPlugin"
```

### 원시 출력

도구가 반환한 전체 출력. 별도 stderr 스트림 표시는 없었고 반환에 오류 메시지는 없었다.

```text
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-basic-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.1.0-beta1.zip: OK
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-basic-actions/lead-engineer/implementation-v1/source.sha256: OK
c4f555e1edf8b66dc38d5d79bc58aaf71a4343612364dd102fc6218c0acb5c11 com.ulanzi.ulanzigimp.ulanziPlugin/catalog/actions.json
c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4 com.ulanzi.ulanzigimp.ulanziPlugin/libs/LICENSE
4d6581c19e34379cf28f4c56835545a81f8c036e4395f40f1e449debdb57302e com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/constants.js
1167eaf1c4dce87942186bd35042851a3925ba8f19932dbd42e8050f991027c5 com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/eventEmitter.js
3b6948510c2136d8e58c9337682fbcd7d02aad8d67a5befa7bd1691e897aaae2 com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/timers.js
ebd369d1616ef77d93701ecd0ddf95f0c1dc1e4e248aa6c3e3db5f68d250112b com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/ulanziApi.js
6f13551f6e2d771401e2ddf8763d22d692b5ecfc0dd2ddcaa4ddde5e7274691e com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/utils.js
c50a3972c56b1c1ea8b82be541fac54d23ab0442f5e23585481ebdb53b91882e com.ulanzi.ulanzigimp.ulanziPlugin/manifest.json
ee63e4ea2e710b6e80cd5f135a551d119767d33a540973525cb4676995bcc67d com.ulanzi.ulanzigimp.ulanziPlugin/plugin/actions.js
4ef660836f900c72e5bbb249be8d1b21c69b545d1dca11cc1ca85728abacfb79 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/app.html
5a0204f5dd5058c06e4e96c93f6f1eb15015c0157d17edfedd3e4e9d79208c14 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/app.js
aea15c487ae4d869127e7bb372d03783d6aa12999f643234163b12df846cc40c com.ulanzi.ulanzigimp.ulanziPlugin/resources/bucket-fill.png
a59042057792d8a87f494907712a72ba809212db32abb5508bbc084e4cd89dff com.ulanzi.ulanzigimp.ulanziPlugin/resources/color-picker.png
b4a4463e5abee51cb9c7e513597f543ce6a64dc47ed639fc670fdf343ae654db com.ulanzi.ulanzigimp.ulanziPlugin/resources/copy.png
2529f91d20d187cab88b2cb955d4c20f29cf0db9071d6df53ba0cef9369da6d3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/crop.png
7d7562d88011a311fd6de8dea1e16afde3821999772fedd7d6989cc2cdc9fb79 com.ulanzi.ulanzigimp.ulanziPlugin/resources/cut.png
9d790cc865618158b13e5fee204266849b8caff62f898119f3fb065248ddd059 com.ulanzi.ulanzigimp.ulanziPlugin/resources/duplicate-layer.png
4b46ff707990f16c96eb1fca9404fd667599ac7738a7ba20295d853386c03c2e com.ulanzi.ulanzigimp.ulanziPlugin/resources/ellipse-select.png
d6aff78127cd8d5d7cef7c9fa01f2a3fbff52a9baecbf480f72e7b6c6ba16058 com.ulanzi.ulanzigimp.ulanziPlugin/resources/eraser.png
e75c9b97b6ed4f10945c43638129dff364e079069551714536b85b887b03fdb0 com.ulanzi.ulanzigimp.ulanziPlugin/resources/export.png
f66640297230f76c0177798aa6325cb86eade0458d6fae5d340ca76c1987fa2f com.ulanzi.ulanzigimp.ulanziPlugin/resources/free-select.png
e32586b011d6b224cf4cdb91575d0fba0ac3e64f5d68ca71cb23489b5e908ba4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/fuzzy-select.png
f165be75d529885ea1bc5b1085a1c4e92681a0906d17b5797d30e2573e3b638a com.ulanzi.ulanzigimp.ulanziPlugin/resources/gimp.png
20e2d4daa9a3a365100d4b33a261af0913a27892f155bed2cd82a2458e85b1d9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/gradient.png
4b3dc88aaccb807800167717f271433c829e7b45f65f42f1adc46f0fcafe45f5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/move.png
5a9c919d5aeaa158ab1c1671efe0fb0e1a7a1f00b82f497dc0cf1c57a819caca com.ulanzi.ulanzigimp.ulanziPlugin/resources/new-image.png
46686af97c0838545faa785a4291fa7f1aa9f07035b32e7a403ae96f115961df com.ulanzi.ulanzigimp.ulanziPlugin/resources/new-layer.png
88dfa80dd293d18a14904af76ea7aea382354819d3a6ea3f275b6c8ada95f9ca com.ulanzi.ulanzigimp.ulanziPlugin/resources/open.png
360ae13ff1f5097077e2399107f4a983172051035e643e21c91a5dd230a55883 com.ulanzi.ulanzigimp.ulanziPlugin/resources/paintbrush.png
b87108d88d6c5cff067914af954ce8801fc7e561eab619bc655e6ff2571d22b9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/paste.png
e4e51ca7f5463cb16904b09b0ce7bee1f551ba1493ca64353b10bf3d61f6fc64 com.ulanzi.ulanzigimp.ulanziPlugin/resources/pencil.png
fa1a878a58fe7952cefe647559198b6e1038c037bcf623e1d527be7fec06bd06 com.ulanzi.ulanzigimp.ulanziPlugin/resources/rectangle-select.png
94dcc4d780a884ea63cf1f02fecb0a3c0664ccc56076ee5aba6c9c13181f4db5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/redo.png
42a40e5067b9d1c9524bb9a43c04c96bcbcf1754339f03c05b7c86b377ee1dee com.ulanzi.ulanzigimp.ulanziPlugin/resources/rotate.png
0de8725f0dc182f6c5df9a4ed550a4baca86ecebb9f0f442073322b8f04c7117 com.ulanzi.ulanzigimp.ulanziPlugin/resources/save.png
91f361089e12bfb19760ecf024b2a343c64f9d83169b47fb22db211e548eb95b com.ulanzi.ulanzigimp.ulanziPlugin/resources/scale.png
1a5375057786251b5cb153b65d5c1a6e6697398cf2414dad2fd97db271dd2dd5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-all.png
efb4c9debbed10c8924a0581c17c878a639b60e0301b1fdfe24bc90f56cd80a3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-invert.png
407c242465b3ab9bd5d9436cb1759ecca604f68c00d61c6cdad5541a93118cdd com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-none.png
11ad8796e2114d5da215c4bb9938abc7d1bfe8f23df34541cf17e61195484dd4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/text.png
95ec404013f33e6567d85a62cb08b2a46d3eb29d5352ecf26a1b99d6594a6902 com.ulanzi.ulanzigimp.ulanziPlugin/resources/undo.png
d222a5253b6968ba6bde95a783ee3a49a33374b0b125701e41937312e6a87af5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-100.png
23dc98d262244a44de7a18ab64ed14f152002a7cffa17628c59a3e37a35815ec com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-fit.png
b89b4b7502043be2bf78e8d0b2e0954eebc305fb999fbaef2ee42d71fb8097ed com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-in.png
1657a3288e49b8ad604319e2c99cd31ef397d4d5e6d2aff42cb390d9738b9cfe com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-out.png
45 file paths and contents match.
C1 manifest references and C2 packaged SDK: 33 mappings, inactivity, and connection cases observed.
```

## 관찰 내용과 한계

- **C1:** 비교 도구는 별도 ZIP 두 개의 45개 내부 파일 경로와 바이트가 일치한다고 출력했다. 컨테이너 바이트·메타데이터는 비교하지 않았다. Node 검사는 플러그인 폴더와 매니페스트의 UUID/액션 이름·키·대상, 진입점 및 스크립트 순서, 아이콘 파일과 PNG 서명, SDK 라이선스 참조를 확인한 뒤 완료 메시지를 출력했다. Studio의 표시 또는 로딩을 관찰한 것은 아니다.
- **C2:** 완료 메시지에 도달하기 전에 러너는 추출본의 SDK와 진입점을 실행하고 `hotkey()` 호출 및 계측 WebSocket의 `hotkey` 프레임을 대조했다. 코드의 관찰 항목은 등록된 매핑 33개 각각 1회, 동일 액션의 두 슬롯 각각 1회, 미등록 UUID와 `add`/`keydown`/`keyup`/`setactive`(true 및 false)에서 0회, 초기 연결 전과 종료 뒤 0회, 연결을 다시 열 때 과거 요청 0회 및 새 `run` 1회다. 연결 불가 상태에서 검사 흐름을 중단하는 예외는 출력되지 않았다. 러너는 항목별 원시 프레임을 출력하지 않는다. 실제 WebSocket 연결, 자동 재연결, Windows 키 해석, 포커스 및 `mstsc` 전달은 이 관찰 대상이 아니다.
- **미실행:** 요청 블록 안에 건너뛴 항목은 없다. C3, Windows 설치, Studio 실기기 목록·배치, D200H와 원격 GIMP 동작, 사용자 자료는 이번 요청 밖이며 관찰하지 않았다. 베타 전달 효과: Main의 `05_request.md`에 따르면 `NOT_ATTEMPTED`. Validator도 설치·전달·외부 쓰기를 시도하지 않았다.

요청 실행 완결성: `complete` (실행 범위만 기록). 대체·재시도 없음.

## 자원 인계

- 이 Work 보고서에 원시 출력을 보존했다. Validator가 관찰 중 만든 `O/regenerated.zip`, `O/extracted/`와 배정된 run 디렉터리 `O`만 이 보고서 보존 후 정리한다. 정리 결과는 Main 반환에 별도로 기록한다. 역할 상위 디렉터리 `host:.work/gimp-basic-actions/validator/`는 정리 범위 밖이다.
- `R`의 최종 후보·소스 스냅샷·해시와 기존 자료는 Main(Lead Engineer) 소유다. 이 실행에서는 읽기 전용이었고, Main이 필요한 후속 관찰·전달 및 증거 보존을 마치기 전에는 정리하지 않는다.
- `S`의 고정 SDK는 Foundation에서 Main으로 인계한 로컬 자원이다(제품 `AGENTS.md`). 이 실행에서는 읽기 전용이었고, 보존할 SDK 파일과 재현 절차를 확정하고 필요한 증거를 보존한 후에만 Main이 정리 여부를 다룬다.
