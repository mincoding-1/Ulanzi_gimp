# Validator 관찰 — 0.2.0-beta1 최종 ZIP

## 관찰 식별

- Phase 05 / `gimp-workflow-actions` / WU-01 (`WU-001`). Main 요청: [05_request.md](05_request.md)의 8–26행 Bash 블록. CWD: `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`.
- 근거: [02_plan.md](02_plan.md) v1 U1/U2, [_pipeline_state.json](_pipeline_state.json)의 2026-11-30 사용자 Plan 승인, [WU 재감사](04_impl_audit_WU-001_attempt-002.md), [검증 계약 v2](03_validation_contract_WU-001_v2.md)가 유지하는 [검증 계약 v1](03_validation_contract.md)의 U1/U2, [제품 실행 안내](../../../docs/build.md).
- 최종 대상: 호스트 상대 `.work/gimp-workflow-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.2.0-beta1.zip`, SHA-256 `26f337436b964c8b1045d7c0dce05f77628c3150bdb8333d410798a1ebd89724`.
- 비교 기준: 호스트 상대 `.work/gimp-basic-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.1.0-beta1.zip`, SHA-256 `094432e797bba9bcb3435e6234716733cb5b550276e35349db8b067df649425b`.
- 소스 후보 v2: 호스트 상대 `.work/gimp-workflow-actions/lead-engineer/implementation-v2/source/` 및 동위 `source.sha256`, 목록 SHA-256 `7b963affe53dbd57200e8c8a34cce878e56fc459c5a3b7ff88e5cca2249530f9`. 같은 목록을 제품 CWD와 v2 스냅샷 각각에 적용했다.
- SDK: 호스트 상대 `.work/setup-gimp/project-foundation/initial-host/sdk/common-html`. 빌더는 이 저장소에서 `79de0b0b087546e684afd23f97223f7a7bc392da`의 지정 SDK 파일을 `git show`로 읽는다. 호출 런타임: `/usr/bin/python3`, `/home/ubuntu/.local/bin/node`. 별도 버전 또는 SDK HEAD 조회는 하지 않았다.

## 실행 및 직접 관찰

공급된 전체 블록을 한 번 순서대로 실행했다. 시작 `2026-11-30T02:32:07.406219311Z`, 종료 `2026-11-30T02:32:07.593004143Z` (UTC, 외부 타이밍 계측 약 0.187초). 정상 종료, 블록 종료 코드 `0`. 요청 내 미실행 항목 없음. 요청 실행 완결성: `complete`. 명령 대체·재시도 없음.

| 항목 (요청 행) | 실행 | 직접 관찰 |
|---|---|---|
| 입력 식별 16–20 | 실행됨 | 최종 ZIP, 비교 ZIP, 소스 목록 해시 확인이 `OK`를 출력했다. 제품 CWD와 소스 스냅샷의 목록 대조는 `--quiet`로 별도 출력 없이 후속 명령으로 진행했다. |
| 로컬 출력 21–24 | 실행됨 | 지정한 새 `integration-v1/` 아래에서 재생성 ZIP과 최종 ZIP의 추출본을 만들었다. `check-zip.py`가 경로·내용 대조 결과로 파일 50개와 각 파일의 해시를 출력했다. ZIP 컨테이너 바이트 자체를 비교하지 않았다. |
| 기준 ZIP 비교 25 | 실행됨 | `check-update.py`가 동일 플러그인 식별자, 기존 33개 액션 객체·카탈로그 행 및 리소스·런타임, 신규 5개를 요약했다. 생성 매핑 파일(`plugin/actions.js`) 자체는 기준본과의 바이트 동일성 검사에서 제외되며, 최종 매핑은 다음 검사에서 실행된다. |
| 추출본 모의 실행 26 | 실행됨 | `test-plugin.mjs`가 매니페스트 참조, 패키지 SDK, 38개 매핑, 비실행·연결 조건을 요약했다. 실행은 Node VM과 가짜 WebSocket/타이머를 사용했으며, 개별 매핑 또는 이벤트별 결과를 출력하지 않았다. |

### 범위 한계 및 작업 발생 기록

Main 요청에 따른 베타 전달: `NOT_ATTEMPTED`. Validator는 설치, 전달, 배포, 게시, 네트워크 연결, 사용자 폴더 접근, 장치 조작 또는 소스/State 변경을 하지 않았다. Windows 사용자 복사본, Studio 화면·키 해석, D200H 슬롯 배치 보존, `mstsc`를 통한 실제 GIMP 동작과 U3는 관찰 대상이 아니었다.

### 원시 출력

아래는 타이밍·종료 계측을 포함한 도구의 전체 출력이다.

```text
OBSERVATION_START_UTC=2026-11-30T02:32:07.406219311Z
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-workflow-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.2.0-beta1.zip: OK
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-basic-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.1.0-beta1.zip: OK
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-workflow-actions/lead-engineer/implementation-v2/source.sha256: OK
0608f2a30ce4def7b8e96603cf58a4914f4b8e71a706a42a1aa2ffed79ea07f1 com.ulanzi.ulanzigimp.ulanziPlugin/catalog/actions.json
c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4 com.ulanzi.ulanzigimp.ulanziPlugin/libs/LICENSE
4d6581c19e34379cf28f4c56835545a81f8c036e4395f40f1e449debdb57302e com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/constants.js
1167eaf1c4dce87942186bd35042851a3925ba8f19932dbd42e8050f991027c5 com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/eventEmitter.js
3b6948510c2136d8e58c9337682fbcd7d02aad8d67a5befa7bd1691e897aaae2 com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/timers.js
ebd369d1616ef77d93701ecd0ddf95f0c1dc1e4e248aa6c3e3db5f68d250112b com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/ulanziApi.js
6f13551f6e2d771401e2ddf8763d22d692b5ecfc0dd2ddcaa4ddde5e7274691e com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/utils.js
352aa0e37caa0553dce52f2dc690aa2cb989161e7ec15ce293a70a1a32fc7a32 com.ulanzi.ulanzigimp.ulanziPlugin/manifest.json
94b5535c128f5a9dafe7f949300fcf546ff5bd4a8d44599d46cc74360a3cb820 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/actions.js
4ef660836f900c72e5bbb249be8d1b21c69b545d1dca11cc1ca85728abacfb79 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/app.html
5a0204f5dd5058c06e4e96c93f6f1eb15015c0157d17edfedd3e4e9d79208c14 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/app.js
aea15c487ae4d869127e7bb372d03783d6aa12999f643234163b12df846cc40c com.ulanzi.ulanzigimp.ulanziPlugin/resources/bucket-fill.png
a59042057792d8a87f494907712a72ba809212db32abb5508bbc084e4cd89dff com.ulanzi.ulanzigimp.ulanziPlugin/resources/color-picker.png
b4a4463e5abee51cb9c7e513597f543ce6a64dc47ed639fc670fdf343ae654db com.ulanzi.ulanzigimp.ulanziPlugin/resources/copy.png
2529f91d20d187cab88b2cb955d4c20f29cf0db9071d6df53ba0cef9369da6d3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/crop.png
7d7562d88011a311fd6de8dea1e16afde3821999772fedd7d6989cc2cdc9fb79 com.ulanzi.ulanzigimp.ulanziPlugin/resources/cut.png
78a2c167ffc4194ee8bf8d186e52d468be6b50fa8c4b4e45071846c35c3bada7 com.ulanzi.ulanzigimp.ulanziPlugin/resources/default-colors.png
9d790cc865618158b13e5fee204266849b8caff62f898119f3fb065248ddd059 com.ulanzi.ulanzigimp.ulanziPlugin/resources/duplicate-layer.png
4b46ff707990f16c96eb1fca9404fd667599ac773a7ba20295d853386c03c2e com.ulanzi.ulanzigimp.ulanziPlugin/resources/ellipse-select.png
d6aff78127cd8d5d7cef7c9fa01f2a3fbff52a9baecbf480f72e7b6c6ba16058 com.ulanzi.ulanzigimp.ulanziPlugin/resources/eraser.png
2e0cdd5a57587ecd05d8afcc6a4d3bd13de92c83245e8cfe1b3810886271580f com.ulanzi.ulanzigimp.ulanziPlugin/resources/export-as.png
e75c9b97b6ed4f10945c43638129dff364e079069551536b85b887b03fdb0 com.ulanzi.ulanzigimp.ulanziPlugin/resources/export.png
f66640297230f76c0177798aa6325cb86eade0458d6fae5d340ca76c1987fa2f com.ulanzi.ulanzigimp.ulanziPlugin/resources/free-select.png
e32586b011d6b224cf4cdb91575d0fba0ac3e64f5d68ca71cb23489b5e908ba4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/fuzzy-select.png
f165be75d529885ea1bc4e92681a0906d17b5797d30e2573e3b638a com.ulanzi.ulanzigimp.ulanziPlugin/resources/gimp.png
20e2d4daa9a3a365100d4b33a261af0913a27892f155bed2cd82a2458e85b1d9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/gradient.png
4b3dc88aaccb807800167717f271433c829e7b45f42f1adc46f0fcafe45f5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/move.png
5a9c919d5aeaa158ab1c1671efe0fb0e1a7a1f00b82f497dc0cf1c57a819caca com.ulanzi.ulanzigimp.ulanziPlugin/resources/new-image.png
46686af97c0838545faa785a4291fa7f1aa9f07035b32e7a403ae96f115961df com.ulanzi.ulanzigimp.ulanziPlugin/resources/new-layer.png
88dfa80dd293d18a14904af76ea7aea382354819d3a6ea3f275b6c8ada95f9ca com.ulanzi.ulanzigimp.ulanziPlugin/resources/open.png
360ae13ff1f5097077f4a983172051035e643e21c91a5d230a55883 com.ulanzi.ulanzigimp.ulanziPlugin/resources/paintbrush.png
b87108d88d6c5cff067914af954ce8801fc7e561eab619bc655e6ff2571d22b9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/paste.png
e4e51ca7f5463cb16904b09b0ce7bee1f551ba1493ca64353b10bf3d61f6fc64 com.ulanzi.ulanzigimp.ulanziPlugin/resources/pencil.png
4accac8ad4a40ebf9deba64f1305786ff7ab46331b10710c6957ab130a64969d com.ulanzi.ulanzigimp.ulanziPlugin/resources/quick-mask.png
fa1a878a58fe7952cefe647559198b6e1038c037bcf623e1d527be7fec06bd06 com.ulanzi.ulanzigimp.ulanziPlugin/resources/rectangle-select.png
94dcc4d780a884ea63cf1f02fecb0a3c0664ccc56076ee5aba6c9c13181f4db5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/redo.png
42a40e5067b9d1c9524bb9a43c04c96bcbcf1754339f03c05b7c86b377ee1dee com.ulanzi.ulanzigimp.ulanziPlugin/resources/rotate.png
c66fddd3ed27347c571ea5bcfb502dca35cd551bfa5ea63e19f9e7f4a289e5a6 com.ulanzi.ulanzigimp.ulanziPlugin/resources/save-as.png
0de8725f0dc182f6c5df9a4ed550a4baca86ecebb9f0f442073322b8f04c7117 com.ulanzi.ulanzigimp.ulanziPlugin/resources/save.png
91f361089e12bfb19760ecf024b2a343c64f9d83169b47fb22db211e548eb95b com.ulanzi.ulanzigimp.ulanziPlugin/resources/scale.png
1a5375057786251b5cb153b65d5c1a6e6697398cf2414dad2fd97b271dd2dd5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-all.png
efb4c9debbed10c8924a0581c17c878a639b60e0301b1fdfe24bc90f56cd80a3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-invert.png
407c242465b3ab9bd5d9436cb1759ecca604f68c00d61c6cdad5541a93118cdd com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-none.png
4deb1a6c40f5a7c88eb62f1c7861103c035d5a394185ac5f59b4ee317da3d7c9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/swap-colors.png
11ad8796e2114d5da215c4bb9938abc7d1bfe8f23df34541cf17e61195484dd4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/text.png
95ec404013f33e6567d85a62cb08b2a46d3eb29d5352ecf26a1b99d6594a6902 com.ulanzi.ulanzigimp.ulanziPlugin/resources/undo.png
d222a5253b6968ba6bde95a783ee3a49a33374b0b125701e41937312e6a87af5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-100.png
23dc98d262244a44de7a18ab64ed14f152002a7cffa17628c59a3e37a35815ec com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-fit.png
b89b4b7502043be2bf78e8d0b2e0954eebc305fb999fbaef2ee42d71fb8097ed com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-in.png
1657a3288e49b8ad604319e2c99cd31ef397d4d5e6d2aff42cb390d9738b9cfe com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-out.png
50 file paths and contents match.
Same plugin identity, existing 33 action objects and catalog rows, resources and runtime; exactly five additions.
Manifest references and packaged SDK: 38 mappings, inactivity, and connection cases observed.
OBSERVATION_END_UTC=2026-11-30T02:32:07.593004143Z
OBSERVATION_EXIT=0
```

### 임시 경로와 보존

- Validator 임시 산출물은 호스트 상대 `.work/gimp-workflow-actions/validator/integration-v1/`의 `regenerated.zip`과 `extracted/`이다. 이 보고서에 원시 출력을 보존한 뒤 이번 실행이 생성한 `integration-v1/`만 정리하는 권한을 받았다. 상위 `.work/gimp-workflow-actions/validator/`는 해당 정리 범위 밖이다. 실제 정리 결과는 Main 반환 메시지에 기록한다.
- 최종 ZIP, v2 스냅샷과 목록, 선행 비교 ZIP은 Main의 보존 자료다. 이 관찰의 식별 및 재현에 사용한 원본이므로 그대로 두었다. SDK는 Foundation에서 Main으로 인계한 재현 자원이고 두 런타임은 기존 호스트 자원이다. 정리는 해당 소유자가 필요한 증거를 보존하고 후속 검토·실행 의존성이 끝난 후 별도 범위에서 다룬다.
