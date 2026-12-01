# Validator 관찰 — Phase 05 / `05_request.md`

## 대상과 근거

- Work: `gimp-advanced-catalog`, WU-01, Phase 05 U1/U2. 요청과 유일한 실행 항목: [`05_request.md:8–26`](05_request.md#L8-L26). 제품 작업 디렉터리: `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project` (Linux). 아래 `host:` 경로는 `/home/ubuntu/dev/Ulanzi_Plugins/gimp` 기준이다.
- 승인 근거: [`02_plan_v2.md`](02_plan_v2.md), [`_pipeline_state.json`](./_pipeline_state.json)의 2026-12-02 승인 기록, [`03_step_WU-001.md`](03_step_WU-001.md)·[`03_step_audit_WU-001.md`](03_step_audit_WU-001.md)·[`03_validation_contract.md`](03_validation_contract.md), [`04_impl_audit_WU-001_attempt-002.md`](04_impl_audit_WU-001_attempt-002.md), 제품 AGENTS·Architecture·[`docs/build.md`](../../../docs/build.md).
- 후보 `Z`: `host:.work/gimp-advanced-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.6.0-beta1.zip`, SHA-256 `651633cea485447ff6f0d442fad05a1eb398b7381851b08fecafbfdbff1c8703`. 소스 리비전은 v2 `host:.work/gimp-advanced-catalog/lead-engineer/implementation-v2/source/`와 같은 디렉터리의 `source.sha256`(SHA-256 `6241ca0480eb7c552eb0af22f3d3293e200075a7fc483b710a1a5ec413ac7c05`)로 식별했다. v2 동결본을 빌드하고 제품 cwd의 검사기를 사용했다.
- 기준 `B`: `host:.work/gimp-retouch-navigation/lead-engineer/implementation-v2/Ulanzi_gimp-0.5.0-beta1.zip`, SHA-256 `84d5109af2ce0686854945362c46a261f4e740e8f0445eb1603ad3cda8506272`.
- SDK `S`: `host:.work/setup-gimp/project-foundation/initial-host/sdk/common-html`, 빌더가 요청하는 로컬 Git 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`. 실행 경로는 `/usr/bin/python3`, `/home/ubuntu/.local/bin/node`. 별도의 런타임 버전 명령은 실행하지 않았다.

## 실행 사실

| 항목 | 지정 명령 | 실행 | 시작 / 종료 (호스트 시각) | 종료 | 원시 결과 |
|---|---|---|---|---|---|
| 1 | `05_request.md:8–26`의 Bash 블록 | 원문 그대로 1회. 블록 바깥에서만 시각과 종료를 기록 | `2026-12-02T05:29:19+0900` / `2026-12-02T05:29:19+0900`; 아래 epoch 값 참조 | 정상 종료 `0`; `real 0.210s` | 아래 합쳐진 도구 출력 |

- 후보·기준·소스 목록은 각각 `OK`를 출력했다. `--quiet`로 실행된 제품 작업 트리와 v2 스냅샷의 목록 대조 모두 다음 명령으로 넘어갔다. 블록의 `set -eu`가 유지된 채 마지막 명령에 도달했다.
- U1: 검사기가 후보와 재생성본의 내부 경로와 내용 131개 일치를 보고했고 후보를 지정 스크래치에 추출했다. 비교 대상은 ZIP 멤버 경로와 내용이며, ZIP 컨테이너 자체의 바이트 동일성은 실행 항목에 없다. 갱신 검사기는 같은 플러그인 식별자, 기존 96개 액션 객체·카탈로그 행·리소스·런타임 및 정확히 23개 추가를 보고했다.
- U2: 지정 Node 검사기는 추출본 HTML이 참조하는 실제 포함 스크립트를 모의 WebSocket에서 실행했다. 독립 기대값 119개, 동일 액션 두 슬롯의 각각 1회, 비실행·미등록·외부 UUID·연결 불가의 무전송, 복구 후 과거 무전송과 새 실행 1회, 매니페스트 리소스 참조·경고 문구 검사를 거쳐 마지막 요약을 출력했다. 요약 출력은 개별 이벤트 프레임 원시 덤프가 아니다.

요청 실행 완결성: `complete`. 요청 내 미실행 항목 없음. 대체·재시도 없음.

## 한계와 작업 provenance

- Main이 요청서에 공급한 전달 상태는 `NOT_ATTEMPTED`. 이번 실행은 로컬 ZIP 및 모의 실행만 관찰했다. 전달·게시·외부 쓰기·네트워크 실행·사용자 폴더 접근은 수행하지 않았다.
- Windows 설치·교체 전후 슬롯·Studio 표시/키 해석·실기기 D200H·`mstsc`·원격 GIMP 양성 효과는 범위 밖이며 관찰하지 않았다.

## 정리 및 잔류 자원

- 원시 출력을 이 보고서에 보존한 뒤 이번 실행에서 생성한 `host:.work/gimp-advanced-catalog/validator/integration-v1/`만 제거했다. 재생성 ZIP과 추출본을 포함한 해당 경로가 제거됐음을 확인했다(`Assigned scratch removed; path absent.`). 상위 `host:.work/gimp-advanced-catalog/validator/`는 요청의 정리 범위 밖이라 남겼다. Main이 관리하며, 다른 실행에 사용되지 않고 정리 권한을 확인한 경우에만 제거 대상이다. 백그라운드 작업은 시작하지 않았다.
- 후보 ZIP, v2 소스 목록과 스냅샷, 기준 ZIP, 로컬 SDK는 위에 식별한 경로에 그대로 남았다. Main(lead-engineer)이 관리하는 입력이며, SDK는 제품 AGENTS의 Foundation→Main 인계 자원이다. 후속 관찰·재현에서 더 이상 참조하지 않고 필요한 원본과 증거의 보존을 확인한 뒤에만 소유자가 각각 정리를 결정한다. 선행 감사 증거는 손대지 않았다.
- 이 Observation은 제품 Work 경로에 보존한다. 제품 코드와 권한 State는 변경하지 않았다.

## 원시 출력

```text
START 2026-12-02T05:29:19+0900 epoch=1796156959.650743
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-advanced-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.6.0-beta1.zip: OK
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-retouch-navigation/lead-engineer/implementation-v2/Ulanzi_gimp-0.5.0-beta1.zip: OK
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-advanced-catalog/lead-engineer/implementation-v2/source.sha256: OK
7b1148b0b549cf0af7bd3a3f251d91836eed6941e9805a6df3615c79beced23d com.ulanzi.ulanzigimp.ulanziPlugin/catalog/actions.json
c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4 com.ulanzi.ulanzigimp.ulanziPlugin/libs/LICENSE
4d6581c19e34379cf28f4c56835545a81f8c036e4395f40f1e449debdb57302e com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/constants.js
1167eaf1c4dce87942186bd35042851a3925ba8f19932dbd42e8050f991027c5 com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/eventEmitter.js
3b6948510c2136d8e58c9337682fbcd7d02aad8d67a5befa7bd1691e897aaae2 com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/timers.js
ebd369d1616ef77d93701ecd0ddf95f0c1dc1e4e248aa6c3e3db5f68d250112b com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/ulanziApi.js
6f13551f6e2d771401e2ddf8763d22d692b5ecfc0dd2ddcaa4ddde5e7274691e com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/utils.js
f1797b14486518ebc81e900ee6dbe51924e5fd8e5cd471e5ecc9c88fcb1672c5 com.ulanzi.ulanzigimp.ulanziPlugin/manifest.json
04bb8c28aa512b28ee24f89b876c24da6122220d074c49f1f4ce232b9f79f5b0 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/actions.js
4ef660836f900c72e5bbb249be8d1b21c69b545d1dca11cc1ca85728abacfb79 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/app.html
5a0204f5dd5058c06e4e96c93f6f1eb15015c0157d17edfedd3e4e9d79208c14 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/app.js
690d1b162e2181cd66f005ec59bc231ec90bf008fc520eb562d1bfb398e08183 com.ulanzi.ulanzigimp.ulanziPlugin/resources/action-search.png
a85f613774fafc5d103846f9e56e21565d01d24b4f662550d0ff64c19ee6a289 com.ulanzi.ulanzigimp.ulanziPlugin/resources/airbrush.png
da9a6c226c3045a1acd501031541781eba879fe51721cb13445c5b8d45fc27d7 com.ulanzi.ulanzigimp.ulanziPlugin/resources/align.png
e21f3a3b133e9f563f4dfdebd07ef230b1fde0217baea3b800a4f6e0baf446c4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/anchor-floating.png
7c32e3b4abbf1a292e7d96ff86fffca57ded9ac0a6613828388279a6df50160a com.ulanzi.ulanzigimp.ulanziPlugin/resources/blur-sharpen.png
b9a19cdde7a4bd9ef811e715cac83c67f6a73acadbd01e85732116da391b999a com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-opacity-decrease-10.png
e07256264ed4914d12883bab5c44989565f0b47ebc48cff3d893c2e9721e3433 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-opacity-decrease.png
199d3731a330a5138d250c0f3cf3ed8a1a30238f93190a2f690bcaf04053d28f com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-opacity-increase-10.png
9c8d08c2662e48ed80114f24f76f733d00c4bf256e25397a809217afbcc6dbbd com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-opacity-increase.png
4020c966ddc8ef762a3644c06127543d861598702dcee3f6e2463164e75370a9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-decrease-10.png
73a4c007f4b35b4a70464514b7a839993cd7dbaa54d466c0 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-decrease.png
1bd7fbb5f4594ddfc49af2d7ac2ac66b0a4c4cda080896d4a63546afe8bca96c com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-increase-10.png
6e86fe04c7381c2f477e6672780a6c20740204d8d42b31441a2eb63232eff318 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-increase.png
6dee3c0579377d588815242b4411c55b167c1df9c04482f14a9fb948f30c206d com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-reset.png
aea15c487ae4d869127e7bb372d03783d6aa12999f643234163b12df846cc40c com.ulanzi.ulanzigimp.ulanziPlugin/resources/bucket-fill.png
a1b34aa480666b8a1a6bc377af2343261f4a32f101c3e9a37199f0ba97552e5b com.ulanzi.ulanzigimp.ulanziPlugin/resources/cage-transform.png
b1150ff7f23852e34da72657ee07fd224ee1b8d9294be8bd27f5f6515fd579dd com.ulanzi.ulanzigimp.ulanziPlugin/resources/center-canvas.png
0047578ab495fa45a1a440f671db3d45740feca48e378bfc41339fd217138cc2 com.ulanzi.ulanzigimp.ulanziPlugin/resources/clear-selected-pixels.png
5ef13ca5c0da63e0f8b13f92416838fd9a840d85ba03517553bef42e3febd140 com.ulanzi.ulanzigimp.ulanziPlugin/resources/clone.png
a59042057792d8a87f494907712a72ba809212db32abb5508bbc084e4cd89dff com.ulanzi.ulanzigimp.ulanziPlugin/resources/color-picker.png
cf7be9b3ce9956a29ec4babd0b4a71b9d474fa7e649d8f921f95009393112778 com.ulanzi.ulanzigimp.ulanziPlugin/resources/copy-visible.png
b4a4463e5abee51cb9c7e513597f543ce6a64dc47ed639fc670fdf343ae654db com.ulanzi.ulanzigimp.ulanziPlugin/resources/copy.png
2529f91d20d187cab88b2cb955d4c20f29cf0db9071d6df53ba0cef9369da6d3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/crop.png
9395603c0752fcdd3b79be213967962516717e3e6807703673ae6993f0929bd0 com.ulanzi.ulanzigimp.ulanziPlugin/resources/cut-and-float.png
7d7562d88011a311fd6de8dea1e16afde3821999772fedd7d6989cc2cdc9fb79 com.ulanzi.ulanzigimp.ulanziPlugin/resources/cut.png
78a2c167ffc4194ee8bf8d186e52d468be6b50fa8c4b4e45071846c35c3bada7 com.ulanzi.ulanzigimp.ulanziPlugin/resources/default-colors.png
b955dd14015de914ccd4de343809af35c915a907c6849d15728c3f2742694ca8 com.ulanzi.ulanzigimp.ulanziPlugin/resources/dodge-burn.png
b122bff3b6673f7fc26aec23431e9f3facade8835fb46daa4c0e7ce60a0013db com.ulanzi.ulanzigimp.ulanziPlugin/resources/duplicate-image.png
9d790cc865618158b13e5fee204266849b8caff62f898119f3fb065248ddd059 com.ulanzi.ulanzigimp.ulanziPlugin/resources/duplicate-layer.png
4b46ff707990f16c96eb1fca9404fd667599ac7738a7ba20295d853386c03c2e com.ulanzi.ulanzigimp.ulanziPlugin/resources/ellipse-select.png
d6aff78127cd8d5d7cef7c9fa01f2a3fbff52a9baecbf480f72e7b6c6ba16058 com.ulanzi.ulanzigimp.ulanziPlugin/resources/eraser.png
2e0cdd5a57587ecd05d8afcc6a4d3bd13de92c83245e8cfe1b3810886271580f com.ulanzi.ulanzigimp.ulanziPlugin/resources/export-as.png
e75c9b97b6ed4f10945c43638129dff364e079069551714536b85b887b03fdb0 com.ulanzi.ulanzigimp.ulanziPlugin/resources/export.png
13230a54e358db66095a07e545d0ec62cec3fd8ea523d970e4b3b0ff30697b24 com.ulanzi.ulanzigimp.ulanziPlugin/resources/fill-background.png
0598306804fca1ca24c5533e26493f05358dc8dab9ab882d40b02082015ce81c com.ulanzi.ulanzigimp.ulanziPlugin/resources/fill-foreground.png
b401ac3ecfd20d80e15a9ad265400281300e983b910961aa62a41680a4f9c25d com.ulanzi.ulanzigimp.ulanziPlugin/resources/fill-pattern.png
78baff5731f5a12893da6d9444f3d33447858c8f6761286a419d17eb1d8451ca com.ulanzi.ulanzigimp.ulanziPlugin/resources/fit-window-to-image.png
42bdf234132d937867e183eaef98a7bfab6ca6531a8d867d6d312bea31521a3a com.ulanzi.ulanzigimp.ulanziPlugin/resources/flip.png
f66640297230f76c0177798aa6325cb86eade0458d6fae5d340ca76c1987fa2f com.ulanzi.ulanzigimp.ulanziPlugin/resources/free-select.png
e32586b011d6b224cf4cdb91575d0fba0ac3e64f5d68ca71cb23489b5e908ba4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/fuzzy-select.png
f165be75d529885ea1bc5b1085a1c4e92681a0906d17b5797d30e2573e3b638a com.ulanzi.ulanzigimp.ulanziPlugin/resources/gimp.png
20e2d4daa9a3a365100d4b33a261af0913a27892f155bed2cd82a2458e85b1d9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/gradient.png
bc999b7e5865c19ebd2d1a8a8329295bfe900689de6b9315ac3bdf4f94270228 com.ulanzi.ulanzigimp.ulanziPlugin/resources/handle-transform.png
957c60abb61dc0f8fc02e403d1ddd4d9ce5409e4b7d23b02f96a343f75ec0daa com.ulanzi.ulanzigimp.ulanziPlugin/resources/heal.png
801ee90b6af5a3e7c4f5cb0db590f189c1b36be726e873b59f3e942d94fd4b44 com.ulanzi.ulanzigimp.ulanziPlugin/resources/image-properties.png
f05482a53ea640dd57cbd0a81ed4557bbc28bd2d5ce6836aaf9a56beb0f017bb com.ulanzi.ulanzigimp.ulanziPlugin/resources/ink.png
0e80346ae2c92e230bf2e17b9b0e1d206196c6d01b722a5dff4e2c7774f930ff com.ulanzi.ulanzigimp.ulanziPlugin/resources/last-tool.png
692f824068d328bec06ef7e4fceecf7f192b74d41149233b7297e35f4ba com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-above.png
63bcce6bb2b666c9ba50b3ef59a7df000d92ad79f150257ea72d742e59f021a3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-below.png
e37649a2b42feb18c87208798272b2b9fd30c83f416af0eb7846cdf59af8d23f com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-bottom.png
812955d3f1b71bda357a7b8b1e96324e9bcda4edf67a2dfbbec29df71837e8ac com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-top.png
a99967b9983154c6e932e04552ba3e2217016129ab909fcfce1eff03649d56f9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/measure.png
3036e3e7ce48ac5f6b185d968119e01079ac63d833ff0c400b56b1e203fe2c73 com.ulanzi.ulanzigimp.ulanziPlugin/resources/merge-visible-layers.png
4b3dc88aaccb807800167717f271433c829e7b45f65f42f1adc46f0fcafe45f5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/move.png
b6c620eda4e6fb7175bdc39eb4f4f891a7b3f7b0917570c4a0e14daee310bde2 com.ulanzi.ulanzigimp.ulanziPlugin/resources/mypaint-brush.png
5a9c919d5aeaa158ab1c1671efe0fb0e1a7a1f00b82f497dc0cf1c57a819caca com.ulanzi.ulanzigimp.ulanziPlugin/resources/new-image.png
46686af97c0838545faa785a4291fa7f1aa9f07035b32e7a403ae96f115961df com.ulanzi.ulanzigimp.ulanziPlugin/resources/new-layer.png
b9c878e79f5fb4aede3a3e7ac928f12e28bf382cec6f7e5b024dbec3f07e6c85 com.ulanzi.ulanzigimp.ulanziPlugin/resources/next-swatch-color.png
018b58a5b7d1630f4cacd63de6b52bb5f73295d78556648022d4c21686e57db3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/offset-filter.png
8f10c5dc1564c9a7daa4d22934e9aed6274c3ace4a772a71b87dc3a71a8bd17f com.ulanzi.ulanzigimp.ulanziPlugin/resources/open-as-layers.png
4f5c53b20298d0423e04997402abc0138db1d13b392e6002b1188523c1a28e7c com.ulanzi.ulanzigimp.ulanziPlugin/resources/open-as-link-layer.png
0a006e19b6c554e592517a68ada6a487ba4eb13bac6da5b06f36721d0fcd3296 com.ulanzi.ulanzigimp.ulanziPlugin/resources/open-brushes-panel.png
e6bcc7498f85c854048620d6a8af8981af0a93d81194f605da9d3390ea693d2b com.ulanzi.ulanzigimp.ulanziPlugin/resources/open-gradients-panel.png
cc65922cdfe1107fabb7fc46c72511f7e0d5fd243902bc3d7ee403bc8618e630 com.ulanzi.ulanzigimp.ulanziPlugin/resources/open-layers-panel.png
d902dc618e107bcf2fd0b25b9828e5666e3dbe429280938f8a28e4d1d038288e com.ulanzi.ulanzigimp.ulanziPlugin/resources/open-patterns-panel.png
0e8608480abcca7609edf3ce6ca3e96463aa4d36d36f0664e7cfe5d9d2958fe4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/open-toolbox.png
88dfa80dd293d18a14904af76ea7aea382354819d3a6ea3f275b6c8ada95f9ca com.ulanzi.ulanzigimp.ulanziPlugin/resources/open.png
360ae13ff1f5097077e2399107f4a983172051035e643e21c91a5dd230a55883 com.ulanzi.ulanzigimp.ulanziPlugin/resources/paintbrush.png
788c8d450dbd0d8b0d9884452401f4c15fdf034985377e4bd1fbe827b186d34d com.ulanzi.ulanzigimp.ulanziPlugin/resources/paste-as-new-image.png
a8dcce0df2cfbf4a8ce744bf580e19e2cf40609d693045a763c9e1d3e0aa44f0 com.ulanzi.ulanzigimp.ulanziPlugin/resources/paste-in-place.png
b87108d88d6c5cff067914af954ce8801fc7e561eab619bc655e6ff2571d22b9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/paste.png
51c0b3efb69c522057e248d8203eee4ec3479fa93db32c6db4fbfa8a86ce4aec com.ulanzi.ulanzigimp.ulanziPlugin/resources/paths.png
e4e51ca7f5463cb16904b09b0ce7bee1f551ba1493ca64353b10bf3d61f6fc64 com.ulanzi.ulanzigimp.ulanziPlugin/resources/pencil.png
782a0ddd379a5f803408700f71aa0a393d968b8a5db33ddf041bbe49ac1ca023 com.ulanzi.ulanzigimp.ulanziPlugin/resources/perspective.png
8b05b71952294a652ca5269d869005238b09f1659196f3d000f3b0953066ceb4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/previous-swatch-color.png
4accac8ad4a40ebf9deba64f1305786ff7ab46331b10710c6957ab130a64969d com.ulanzi.ulanzigimp.ulanziPlugin/resources/quick-mask.png
fa1a878a58fe7952cefe647559198b6e1038c037bcf623e1d527be7fec06bd06 com.ulanzi.ulanzigimp.ulanziPlugin/resources/rectangle-select.png
94dcc4d780a884ea63cf1f02fecb0a3c0664ccc56076ee5aba6c9c13181f4db5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/redo.png
de0dd348d9379785cf6713c97f98f45f74e38d8f8a76e50b5ba978b47b06d169 com.ulanzi.ulanzigimp.ulanziPlugin/resources/repeat-last-filter.png
8c1450f496eb8660ae587f91158f192ed2cdd4f22daea285d9aa19ae56161147 com.ulanzi.ulanzigimp.ulanziPlugin/resources/reset-view-orientation.png
b737ed346caee48e679264f8f9e47f51a9366a1167338538e5717a4d6a1121c5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/reshow-last-filter.png
5f7bcf141bbc2261a767967d64e3fffbc5058effafa456c234aa09d8f905d4df com.ulanzi.ulanzigimp.ulanziPlugin/resources/revert-zoom.png
42a40e5067b9d1c9524bb9a43c04c96bcbcf1754339f03c05b7c86b377ee1dee com.ulanzi.ulanzigimp.ulanziPlugin/resources/rotate.png
c66fddd3ed27347c571ea5bcfb502dca35cd551bfa5ea63e19f9e7f4a289e5a6 com.ulanzi.ulanzigimp.ulanziPlugin/resources/save-as.png
0de8725f0dc182f6c5df9a4ed550a4baca86ecebb9f0f442073322b8f04c7117 com.ulanzi.ulanzigimp.ulanziPlugin/resources/save.png
91f361089e12bfb19760ecf024b2a343c64f9d83169b47fb22db211e548eb95b com.ulanzi.ulanzigimp.ulanziPlugin/resources/scale.png
e360f41e99fdb2f13976880207fb76050662be383842a40cce16c348b50afa68 com.ulanzi.ulanzigimp.ulanziPlugin/resources/scissors-select.png
1a5375057786251b5cb153b65d5c1a6e6697398cf2414dad2fd97db271dd2dd5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-all.png
c648c4b24ec313d707e7f56307360282efd9f12cc971b118ffd1d715ce09da4b com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-by-color.png
efb4c9debbed10c8924a0581c17c878a639b60e0301b1fdfe24bc90f56cd80a3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-invert.png
407c242465b3ab9bd5d9436cb1759ecca604f68c00d61c6cdad5541a93118cdd com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-none.png
d10aba2a08633dea9f01d097b2357ee09a849596eed17c5a68975180504583cb com.ulanzi.ulanzigimp.ulanziPlugin/resources/selection-from-path.png
3d683eb245510d4a5064517c6842f7ad4a3eb81a800fefb6afeeea2b9f2c9a05 com.ulanzi.ulanzigimp.ulanziPlugin/resources/shear.png
ffc4f31b907834f043ed4c5cb3b2070cc8c48c704148ae47dd527809c5f14402 com.ulanzi.ulanzigimp.ulanziPlugin/resources/show-in-file-manager.png
c5cc57321898b1495aace2ee52d2a7e72901acc27c0edca44201e4b91688b28e com.ulanzi.ulanzigimp.ulanziPlugin/resources/smudge.png
dd407bed14fca207316d05119b94d19a6143b0b839f8b5f50bf07be1347400b9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/strong-redo.png
47f8f509215bfea3c3b8400424c6c292625a39ad506150bc0edf6bfd8953d594 com.ulanzi.ulanzigimp.ulanziPlugin/resources/strong-undo.png
4deb1a6c40f5a7c88eb62f1c7861103c035d5a394185ac5f59b4ee317da3d7c9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/swap-colors.png
11ad8796e2114d5da215c4bb9938abc7d1bfe8f23df34541cf17e61195484dd4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/text.png
f7c1f97c12981dcfd7a0ec9ac1ebf0ce308d37abe7f4454c064b503e426bd5e1 com.ulanzi.ulanzigimp.ulanziPlugin/resources/toggle-fullscreen.png
e67fd51414c7c8a4c7c3b642c0c69572d5cc38656f5b33196b07d324be30a389 com.ulanzi.ulanzigimp.ulanziPlugin/resources/toggle-guides.png
c16b20562d96ed3221a5e9c8126e36aee0314a33f768d807de5bdaf6c8040588 com.ulanzi.ulanzigimp.ulanziPlugin/resources/toggle-rulers.png
3ebbab2eeef967ed56ce738331544a41a71009a20cba6d438e61f0c886a98765 com.ulanzi.ulanzigimp.ulanziPlugin/resources/toggle-selection-outline.png
6af9f3ad3667869d5cf6dfa1fe53321eaad6c532914c91a057e2136bf7d8fc5b com.ulanzi.ulanzigimp.ulanziPlugin/resources/transform-3d.png
95ec404013f33e6567d85a62cb08b2a46d3eb29d5352ecf26a1b99d6594a6902 com.ulanzi.ulanzigimp.ulanziPlugin/resources/undo.png
49527a0272a2eda592a48b270696e5742e004794df6d2e3cbda35b571d870593 com.ulanzi.ulanzigimp.ulanziPlugin/resources/unified-transform.png
0b93d603d49d4e64d556faf9dc84871b7a9884df2feca941e77bacb0851baa44 com.ulanzi.ulanzigimp.ulanziPlugin/resources/warp.png
d222a5253b6968ba6bde95a783ee3a49a33374b0b125701e41937312e6a87af5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-100.png
847b50be7ab17fa7b2dd8149fb5b41decbf2590a2132ce9da792573d8b21a6eb com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-12-5.png
f2a73f97de949a9df1f1e3ae2e47ff566e0c48769e50aff483de128fde09fad2 com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-1600.png
59af2d66198671507fa68ebea78fc08db454f10a80a67bb80b3fde9db59e75dc com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-200.png
a6afc164776c9480af6a5d18c5fbf0f1ceabae650aec492081098c89ea44362 com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-25.png
f9628b60ff592dfed54f8bc3e6f3f8433ab53bef8d29697472a807eeab0e4da4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-400.png
38140e256636e9094fa343b5f970814fc3fefb6b4e5efc764487d9775f666fba com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-50.png
e8ed09c98f6fba59fdb3b19824b7206bb3acccbff1a45af344ed665da4ed54cb com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-6-25.png
bfaa38aab226a11d5ce36e6114173a2cec66392ae1631c6fd3b62b31ac2cae5c com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-800.png
23dc98d262244a44de7a18ab64ed14f152002a7cffa17628c59a3e37a35815ec com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-fit.png
b89b4b7502043be2bf78e8d0b2e0954eebc305fb999fbaef2ee42d71fb8097ed com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-in.png
1657a3288e49b8ad604319e2c99cd31ef397d4d5e6d2aff42cb390d9738b9cfe com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-out.png
6d27b70c541bd9071924fdeeedd70ffea7c5e5a3dc4bbb98b8f7c1eb5330b0a9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-tool.png
131 file paths and contents match.
Same plugin identity, existing 96 action objects and catalog rows, resources and runtime; exactly 23 additions.
Manifest references and packaged SDK: 119 mappings, inactivity, and connection cases observed.

real	0m0.210s
user	0m0.165s
sys	0m0.050s
END 2026-12-02T05:29:19+0900 epoch=1796156959.861122 exit=0
```
