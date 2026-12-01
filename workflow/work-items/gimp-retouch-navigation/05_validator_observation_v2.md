# Validator 관찰 v2 — 0.5.0-beta1 최종 ZIP

## 관찰 대상

- Phase 05, WU-01(WU-001). 요청 `05_request_v2.md:7`이 지정한 `05_request.md:8–26`의 단일 Bash 블록을 제품 cwd `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`에서 변경 없이 1회 실행했다. 선행 불변 보고 `05_validator_observation.md`는 0/1 미실행이며 이번 실행과 구별한다.
- 기준: 사용자 승인 `02_plan.md` v1 U1/U2 및 `_pipeline_state.json`, `03_step_WU-001.md`, 기본 검증 계약과 v2/v3 보완, `04_implementation_WU-001_v3.md` 및 `04_impl_audit_WU-001_attempt-003.md`, 제품 AGENTS·기준 문서·`docs/build.md`, 활성 Profile 및 Manual55.
- 실행에서 고정한 실제 대상: `host:.work/gimp-retouch-navigation/lead-engineer/implementation-v2/Ulanzi_gimp-0.5.0-beta1.zip` SHA-256 `84d5109af2ce0686854945362c46a261f4e740e8f0445eb1603ad3cda8506272`; 동일 작업 루트의 `implementation-v3/source/`와 `implementation-v3/source.sha256`(목록 SHA-256 `d5a8e4b16a6f8bfe6ae4b86cd58b7c3d3abda72139cb268ec3e261d0c97fc83b`); 기준 `host:.work/gimp-compositing-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.4.0-beta1.zip` SHA-256 `0f660bcd874ad51079fc074ded2b706db3a858af9ac542831dcf1d4427999688`.
- 입력 식별 조정의 출처는 Main의 `05_request_v2.md:5`이다. Main은 감사 3행의 전체 목록·구현 보고서·후보 ZIP 식별값을 실제 해시와 대조했고, 양쪽 안내 파일의 해시는 `74c96aa26419171291afe5004c0f6a65b7064ddf5b623226dd471d201c062fb4`, 감사 9행의 61자리 표기는 `65b` 누락이라고 보고했다. 이번 블록은 지정된 전체 목록 해시 및 목록 내 파일을 제품 cwd와 동결 소스 양쪽에서 대조했다. 안내 파일의 개별 해시를 별도 출력하지 않았다.
- 로컬 SDK `host:.work/setup-gimp/project-foundation/initial-host/sdk/common-html`, 빌더 고정 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`; 실제 호출 경로 `/usr/bin/python3`, `/home/ubuntu/.local/bin/node`. 별도 런타임 버전 조회는 하지 않았다.

## 실행·종료

| 요청 항목 | 실행 | 시각 (UTC) | 종료 | 원시 근거 |
|---|---|---|---|---|
| `05_request.md:8–26` | 1/1, 마지막 Node 검사까지 실행 | 도구 호출 직전 `2026-11-30T12:19:30.234Z` / 반환 직후 `2026-11-30T12:19:44.217Z`; 관찰 구간 13.983초 | 정상 반환(코드 0), 시간 초과·시그널 보고 없음 | 아래 도구 출력 전체. 개별 명령 시각·프로세스 자체의 정밀 시작/종료 시각은 계측하지 않았다. |

요청 실행 완결성: `complete`. 실행되지 않은 블록 항목, 대체 또는 재시도 없음. 단일 블록의 `set -eu` 상태로 최종 출력까지 도달했다. 세 지정 해시 대조는 각각 `OK`를 출력했고, 양쪽 소스 검사와 재생성은 별도 결과 줄 없이 다음 단계로 진행했다.

## 원시 출력

표준 출력·오류를 분리하지 않는 셸 도구 반환을 그대로 보존한다. 별도 stderr 줄은 표시되지 않았다.

```text
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-retouch-navigation/lead-engineer/implementation-v2/Ulanzi_gimp-0.5.0-beta1.zip: OK
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-compositing-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.4.0-beta1.zip: OK
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-retouch-navigation/lead-engineer/implementation-v3/source.sha256: OK
b5818b7d3c3762c6c0ad3fa1a44c6377225e0cad168ef62322e321cf10e14892 com.ulanzi.ulanzigimp.ulanziPlugin/catalog/actions.json
c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4 com.ulanzi.ulanzigimp.ulanziPlugin/libs/LICENSE
4d6581c19e34379cf28f4c56835545a81f8c036e4395f40f1e449debdb57302e com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/constants.js
1167eaf1c4dce87942186bd35042851a3925ba8f19932dbd42e8050f991027c5 com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/eventEmitter.js
3b6948510c2136d8e58c9337682fbcd7d02aad8d67a5befa7bd1691e897aaae2 com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/timers.js
ebd369d1616ef77d93701ecd0ddf95f0c1dc1e4e248aa6c3e3db5f68d250112b com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/ulanziApi.js
6f13551f6e2d771401e2ddf8763d22d692b5ecfc0dd2ddcaa4ddde5e7274691e com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/utils.js
0635b93e3c289ed8a6bc6031bce2e8b0a8ab4bcf04d223ffcda316a445e6f07f com.ulanzi.ulanzigimp.ulanziPlugin/manifest.json
75874257a8572695ebd9a1e11268787bed6478e791b18f0acbe678c2ecb463e0 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/actions.js
4ef660836f900c72e5bbb249be8d1b21c69b545d1dca11cc1ca85728abacfb79 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/app.html
5a0204f5dd5058c06e4e96c93f6f1eb15015c0157d17edfedd3e4e9d79208c14 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/app.js
690d1b162e2181cd66f005ec59bc231ec90bf008fc520eb562d1bfb398e08183 com.ulanzi.ulanzigimp.ulanziPlugin/resources/action-search.png
a85f613774fafc5d103846f9e56e21565d01d24b4f662550d0ff64c19ee6a289 com.ulanzi.ulanzigimp.ulanziPlugin/resources/airbrush.png
da9a6f226c3045a1acd501031541781eba879fe51721cb13445c5b8d45fc27d7 com.ulanzi.ulanzigimp.ulanziPlugin/resources/align.png
7c32e3b4abbf1a292e7d96ff86fffca57ded9ac0a6613828388279a6df50160a com.ulanzi.ulanzigimp.ulanziPlugin/resources/blur-sharpen.png
b9a19cdde7a4bd9ef811e715cac83c67f6a73acadbd01e85732116da391b999a com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-opacity-decrease-10.png
e07256264ed4914d12883bab5c44989565f0b47ebc48cff3d893c2e9721e3433 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-opacity-decrease.png
199d3731a330a5138d250c0f3cf3ed8a1a30238f93190a2f690bcaf04053d28f com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-opacity-increase-10.png
9c8d08c2662e48ed80114f24f76f733d00c4bf256e25397a809217afbcc6dbbd com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-opacity-increase.png
4020c966ddc8ef762a3644c06127543d861598702dcee3f6e2463164e75370a9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-decrease-10.png
73a4c007f4b35b4a70464514b7a8392b425c5007e7a839993cd7dbaa54d466c0 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-decrease.png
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
f05482a53ea640dd57cbd0a81ed4557bbc28bd2d5ce6836aaf9a56beb0f017bb com.ulanzi.ulanzigimp.ulanziPlugin/resources/ink.png
692f824068d328bec06ef7e4fceecf7f192bff8a874d41149233b7297e35f4ba com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-above.png
63bcce6bb2b666c9ba50b3ef59a7df000d92ad79f150257ea72d742e59f021a3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-below.png
e37649a2b42feb18c87208798272b2b9fd30c83f416af0eb7846cdf59af8d23f com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-bottom.png
812955d3f1b71bda357a7b8b1e96324e9bcda4edf67a2dfbbec29df71837e8ac com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-top.png
a99967b9983154c6e932e04552ba3e2217016129ab909fcfce1eff03649d56f9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/measure.png
4b3dc88aaccb807800167717f271433c829e7b45f65f42f1adc46f0fcafe45f5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/move.png
b6c620eda4e6fb7175bdc39eb4f4f891a7b3f7b0917570c4a0e14daee310bde2 com.ulanzi.ulanzigimp.ulanziPlugin/resources/mypaint-brush.png
5a9c919d5aeaa158ab1c1671efe0fb0e1a7a1f00b82f497dc0cf1c57a819caca com.ulanzi.ulanzigimp.ulanziPlugin/resources/new-image.png
46686af97c0838545faa785a4291fa7f1aa9f07035b32e7a403ae96f115961df com.ulanzi.ulanzigimp.ulanziPlugin/resources/new-layer.png
8f10c5dc1564c9a7daa4d22934e9aed6274c3ace4a772a71b87dc3a71a8bd17f com.ulanzi.ulanzigimp.ulanziPlugin/resources/open-as-layers.png
cc65922cdfe1107fabb7fc46c72511f7e0d5fd243902bc3d7ee403bc8618e630 com.ulanzi.ulanzigimp.ulanziPlugin/resources/open-layers-panel.png
88dfa80dd293d18a14904af76ea7aea382354819d3a6ea3f275b6c8ada95f9ca com.ulanzi.ulanzigimp.ulanziPlugin/resources/open.png
360ae13ff1f5097077e2399107f4a983172051035e643e21c91a5dd230a55883 com.ulanzi.ulanzigimp.ulanziPlugin/resources/paintbrush.png
788c8d450dbd0d8b0d9884452401f4c15fdf034985377e4bd1fbe827b186d34d com.ulanzi.ulanzigimp.ulanziPlugin/resources/paste-as-new-image.png
a8dcce0df2cfbf4a8ce744bf580e19e2cf40609d693045a763c9e1d3e0aa44f0 com.ulanzi.ulanzigimp.ulanziPlugin/resources/paste-in-place.png
b87108d88d6c5cff067914af954ce8801fc7e561eab619bc655e6ff2571d22b9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/paste.png
51c0b3efb69c522057e248d8203eee4ec3479fa93db32c6db4fbfa8a86ce4aec com.ulanzi.ulanzigimp.ulanziPlugin/resources/paths.png
e4e51ca7f5463cb16904b09b0ce7bee1f551ba1493ca64353b10bf3d61f6fc64 com.ulanzi.ulanzigimp.ulanziPlugin/resources/pencil.png
782a0ddd379a5f803408700f71aa0a393d968b8a5db33ddf041bbe49ac1ca023 com.ulanzi.ulanzigimp.ulanziPlugin/resources/perspective.png
4accac8ad4a40ebf9deba64f1305786ff7ab46331b10710c6957ab130a64969d com.ulanzi.ulanzigimp.ulanziPlugin/resources/quick-mask.png
fa1a878a58fe7952cefe647559198b6e1038c037bcf623e1d527be7fec06bd06 com.ulanzi.ulanzigimp.ulanziPlugin/resources/rectangle-select.png
94dcc4d780a884ea63cf1f02fecb0a3c0664ccc56076ee5aba6c9c13181f4db5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/redo.png
42a40e5067b9d1c9524bb9a43c04c96bcbcf1754339f03c05b7c86b377ee1dee com.ulanzi.ulanzigimp.ulanziPlugin/resources/rotate.png
c66fddd3ed27347c571ea5bcfb502dca35cd551bfa5ea63e19f9e7f4a289e5a6 com.ulanzi.ulanzigimp.ulanziPlugin/resources/save-as.png
0de8725f0dc182f6c5df9a4ed550a4baca86ecebb9f0f442073322b8f04c7117 com.ulanzi.ulanzigimp.ulanziPlugin/resources/save.png
91f361089e12bfb19760ecf024b2a343c64f9d83169b47fb22db211e548eb95b com.ulanzi.ulanzigimp.ulanziPlugin/resources/scale.png
e360f41e99fdb2f13976880207fb76050662be383842a40cce16c348b50afa68 com.ulanzi.ulanzigimp.ulanziPlugin/resources/scissors-select.png
1a5375057786251b5cb153b65d5c1a6e6697398cf2414dad2fd97db271dd2dd5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-all.png
c648c4b24ec313d707e7f56307360282efd9f12cc971b118ffd1d715ce09da4b com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-by-color.png
efb4c9debbed10c8924a0581c17c878a639b60e0301b1fdfe24bc90f56cd80a3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-invert.png
407c242465b3ab9bd5d9436cb1759ecca604f68c00d61c6cdad5541a93118cdd com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-none.png
3d683eb245510d4a5064517c6842f7ad4a3eb81a800fefb6afeeea2b9f2c9a05 com.ulanzi.ulanzigimp.ulanziPlugin/resources/shear.png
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
59af2d66198671507fa68ebea78fc08db454f10a80a67bb80b3fde9db59e75dc com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-200.png
a6afc164776c9480af6a5d18c5fbf0f1ceabae650aec4920810984c89ea44362 com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-25.png
f9628b60ff592dfed54f8bc3e6f3f8433ab53bef8d29697472a807eeab0e4da4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-400.png
38140e256636e9094fa343b5f970814fc3fefb6b4e5efc764487d9775f666fba com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-50.png
23dc98d262244a44de7a18ab64ed14f152002a7cffa17628c59a3e37a35815ec com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-fit.png
b89b4b7502043be2bf78e8d0b2e0954eebc305fb999fbaef2ee42d71fb8097ed com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-in.png
1657a3288e49b8ad604319e2c99cd31ef397d4d5e6d2aff42cb390d9738b9cfe com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-out.png
6d27b70c541bd9071924fdeeedd70ffea7c5e5a3dc4bbb98b8f7c1eb5330b0a9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-tool.png
108 file paths and contents match.
Same plugin identity, existing 70 action objects and catalog rows, resources and runtime; exactly 26 additions.
Manifest references and packaged SDK: 96 mappings, inactivity, and connection cases observed.
```

## 직접 한계 및 정리 범위

- ZIP 대조는 내부 경로와 바이트이며 재생성 ZIP 자체의 별도 해시는 출력하지 않았다. Node 관찰은 후보 추출본의 로컬 모의 WebSocket으로, 개별 호출·프레임 로그가 아니라 마지막 검사 요약을 출력한다. 운영 네트워크 연결이나 Windows/Studio, D200H, 실제 슬롯, RDP/GIMP 효과, 키보드 배열, 화면·아이콘 시각 검증은 포함하지 않았다.
- Main 제공 효과 기록: 베타 전달 `NOT_ATTEMPTED` (`05_request_v2.md:7`). Validator는 전달·게시·설치·사용자 폴더 접근·제품 소스/State 변경을 하지 않았다.
- 이번 실행은 `host:.work/gimp-retouch-navigation/validator/integration-v1/`에 `regenerated.zip`과 `extracted/com.ulanzi.ulanzigimp.ulanziPlugin/`을 생성했다. 이 보고서에 출력을 보존한 뒤 그 `integration-v1/`만 정리 대상으로 삼는다. 상위 validator 디렉터리는 범위상 남긴다. 지정 후보·v3 소스·기준 ZIP과 SDK는 Main 관리이며, Inspector의 선행 `impl-v1/`, `impl-v2/`는 Inspector 소유다. 후속 참조가 끝나고 필요한 근거를 보존한 뒤 각 소유자가 해당 범위에서 정리할 수 있다.
