# Validator 관찰 — 0.4.0-beta1 최종 ZIP

## 관찰 식별

- Phase 05, WU-01, U1/U2. Main 요청 [`05_request.md`](05_request.md)의 8–26행 단일 Bash 블록.
- 승인 근거: [`02_plan_v5.md`](02_plan_v5.md) 및 [`_pipeline_state.json`](_pipeline_state.json)의 사용자 승인, [`03_step_WU-001_v2.md`](03_step_WU-001_v2.md), [`03_validation_contract_WU-001_v2.md`](03_validation_contract_WU-001_v2.md), [`04_impl_audit_WU-001_attempt-002.md`](04_impl_audit_WU-001_attempt-002.md).
- 호스트: `/home/ubuntu/dev/Ulanzi_Plugins/gimp`. 실제 작업 디렉터리: `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`. 지정 런타임 `/usr/bin/python3`, `/home/ubuntu/.local/bin/node`. 버전 조회는 실행하지 않았다.
- 후보: 호스트 기준 `.work/gimp-compositing-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.4.0-beta1.zip`, SHA-256 `0f660bcd874ad51079fc074ded2b706db3a858af9ac542831dcf1d4427999688`.
- 기준판: `.work/gimp-editing-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip`, SHA-256 `ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23`.
- 소스 리비전: `.work/gimp-compositing-actions/lead-engineer/implementation-v2/source/` 및 그 옆 `source.sha256`(목록 SHA-256 `41a61845a5bba2b56a216102d6ddd0a064b0c02598ac53d5f1e1a9f5cb327a0d`). 동일 81개 목록을 제품 cwd와 v2 스냅샷 둘 다에 대조했다. 재생성은 v2 소스에서 `.work/setup-gimp/project-foundation/initial-host/sdk/common-html`의 고정 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`를 읽는 빌더를 썼다.

## 실행과 직접 관찰

지정 블록을 그대로 한 번 호출했다. 정상 종료, 종료 코드 0. 실행 완결성: `complete` (마지막 Node 검사까지 실행, 요청 내 미실행 항목 없음). 실행 도구 호출 직전/반환 직후 UTC 관측 경계는 각각 `2026-11-30T11:31:39.953Z` / `2026-11-30T11:31:54.160Z`다. 이 구간은 도구 왕복을 포함하며 Bash 프로세스의 정확한 시작·종료 시각이나 소요 시간은 별도로 제공되지 않았다.

- U1: 후보·기준 ZIP과 v2 목록에 대해 `OK` 세 줄이 출력됐다. 제품 cwd와 스냅샷에 대한 `sha256sum --quiet -c`는 별도 출력을 내지 않았으며 `set -eu` 블록은 계속 실행됐다. `check-zip.py`는 경로 안전 검사 후 후보와 재생성본의 82개 내부 경로·내용이 일치한다고 출력했다. 이는 ZIP 컨테이너 파일 자체의 바이트 비교가 아니다. `check-update.py`는 같은 제품 식별자와 기존 46개 등록 객체·카탈로그 행·자산·런타임 및 정확히 24개 추가를 보고했다. 생성 매핑 파일은 이 기준판 바이트 대조에서 제외되며, 실제 매핑은 다음 검사에서 비교했다.
- U1/U2: `test-plugin.mjs`는 추출된 후보의 매니페스트(고유 UUID, 포함 아이콘·스크립트 참조 및 `Delete · 선택이 없으면 활성 레이어나 마스크 전체의 픽셀이 지워질 수 있습니다.` 문구 포함)와 실제 HTML 순서로 읽은 SDK/앱을 검사하고 마지막 요약을 출력했다. 이 요약 앞의 단언은 독립 기대값 70개와 각 `run`당 호출·핫키 프레임 시도 1회, 동일 액션의 두 별개 슬롯 각각 1회, 등록 비실행 및 외부·미등록 이벤트 0회, 모의 연결 전과 종료 후 각각 0회·예외 없음, 모의 복구 중 이전 실행 재전송 0회 및 새 실행 1회를 대조한다. 사례별 출력이나 개별 프레임은 도구가 출력하지 않았다.
- 실행 범위는 로컬 ZIP과 Node VM의 모의 WebSocket/타이머다. U3(Windows 설치·슬롯, Studio의 실제 키 해석과 경고 표시, D200H·`mstsc`·GIMP 효과)는 요청 범위 밖이며 미실행이다. 사용자 폴더·사용자 데이터·실기기에 접근하지 않았다. 0.4.0-beta1 베타 전달: `NOT_ATTEMPTED` (Main 요청의 발생 상태, 이 실행에서 전달하지 않음).

## 증거 보존 시점의 로컬 자원

아래에 전체 원시 출력을 보존했다. 이 요청이 만든 Validator scratch `.work/gimp-compositing-actions/validator/integration-v1/`의 재생성 ZIP과 추출본은 보고서 생성 뒤 정리 대상으로 한정된다. 상위 `validator/`는 요청상 삭제 범위가 아니다. 후보·기준 ZIP, v1 원자료, v2 소스/목록 및 Foundation에서 인계된 고정 SDK는 Main 소관으로 변경·정리하지 않는다. 재현/후속 관찰에 필요한 입력과 증거를 보존하고 공유 소비가 종료된 뒤에만 Main이 이 기존 자료의 정리를 판단한다.

## 원시 출력 (실행 도구 통합 출력)

```text
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-compositing-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.4.0-beta1.zip: OK
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-editing-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip: OK
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-compositing-actions/lead-engineer/implementation-v2/source.sha256: OK
f107ed0684a83ac59ed6b1254ec3972241dce285bea2f20cf1cbbde1708860fe com.ulanzi.ulanzigimp.ulanziPlugin/catalog/actions.json
c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4 com.ulanzi.ulanzigimp.ulanziPlugin/libs/LICENSE
4d6581c19e34379cf28f4c56835545a81f8c036e4395f40f1e449debdb57302e com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/constants.js
1167eaf1c4dce87942186bd35042851a3925ba8f19932dbd42e8050f991027c5 com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/eventEmitter.js
3b6948510c2136d8e58c9337682fbcd7d02aad8d67a5befa7bd1691e897aaae2 com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/timers.js
ebd369d1616ef77d93701ecd0ddf95f0c1dc1e4e248aa6c3e3db5f68d250112b com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/ulanziApi.js
6f13551f6e2d771401e2ddf8763d22d692b5ecfc0dd2ddcaa4ddde5e7274691e com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/utils.js
d248c82114bf2e927fa2de28c5b5d4eb5f8334af396e25ce7007a86783999681 com.ulanzi.ulanzigimp.ulanziPlugin/manifest.json
49032739b779c0370e9cb3e6945a2d8eef6a20707c26b0303898a91abe5d4add com.ulanzi.ulanzigimp.ulanziPlugin/plugin/actions.js
4ef660836f900c72e5bbb249be8d1b21c69b545d1dca11cc1ca85728abacfb79 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/app.html
5a0204f5dd5058c06e4e96c93f6f1eb15015c0157d17edfedd3e4e9d79208c14 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/app.js
da9a6f226c3045a1acd501031541781eba879fe51721cb13445c5b8d45fc27d7 com.ulanzi.ulanzigimp.ulanziPlugin/resources/align.png
e07256264ed4914d12883bab5c44989565f0b47ebc48cff3d893c2e9721e3433 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-opacity-decrease.png
9c8d08c2662e48ed80114f24f76f733d00c4bf256e25397a809217afbcc6dbbd com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-opacity-increase.png
73a4c007f4b35b4a70464514b7a8392b425c5007e7a839993cd7dbaa54d466c0 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-decrease.png
6e86fe04c7381c2f477e6672780a6c20740204d8d42b31441a2eb63232eff318 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-increase.png
6dee3c0579377d588815242b4411c55b167c1df9c04482f14a9fb948f30c206d com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-reset.png
aea15c487ae4d869127e7bb372d03783d6aa12999f643234163b12df846cc40c com.ulanzi.ulanzigimp.ulanziPlugin/resources/bucket-fill.png
0047578ab495fa45a1a440f671db3d45740feca48e378bfc41339fd217138cc2 com.ulanzi.ulanzigimp.ulanziPlugin/resources/clear-selected-pixels.png
5ef13ca5c0da63e0f8b13f92416838fd9a840d85ba03517553bef42e3febd140 com.ulanzi.ulanzigimp.ulanziPlugin/resources/clone.png
a59042057792d8a87f494907712a72ba809212db32abb5508bbc084e4cd89dff com.ulanzi.ulanzigimp.ulanziPlugin/resources/color-picker.png
cf7be9b3ce9956a29ec4babd0b4a71b9d474fa7e649d8f921f95009393112778 com.ulanzi.ulanzigimp.ulanziPlugin/resources/copy-visible.png
b4a4463e5abee51cb9c7e513597f543ce6a64dc47ed639fc670fdf343ae654db com.ulanzi.ulanzigimp.ulanziPlugin/resources/copy.png
2529f91d20d187cab88b2cb955d4c20f29cf0db9071d6df53ba0cef9369da6d3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/crop.png
7d7562d88011a311fd6de8dea1e16afde3821999772fedd7d6989cc2cdc9fb79 com.ulanzi.ulanzigimp.ulanziPlugin/resources/cut.png
78a2c167ffc4194ee8bf8d186e52d468be6b50fa8c4b4e72046c35c3bada7 com.ulanzi.ulanzigimp.ulanziPlugin/resources/default-colors.png
b122bff3b6673f7fc26aec23431e9f3facade8835fb46daa4c0e7ce60a0013db com.ulanzi.ulanzigimp.ulanziPlugin/resources/duplicate-image.png
9d790cc865618158b13e5fee204266849b8caff62f898119f3fb065248ddd059 com.ulanzi.ulanzigimp.ulanziPlugin/resources/duplicate-layer.png
4b46ff707990f16c96eb1fca9404fd667599ac7738a7ba20295d853386c03c2e com.ulanzi.ulanzigimp.ulanziPlugin/resources/ellipse-select.png
d6aff78127cd8d5d7cef7c9fa01f2a3fbff52a9baecbf480f72e7b6c6ba16058 com.ulanzi.ulanzigimp.ulanziPlugin/resources/eraser.png
2e0cdd5a57587ecd05d8afcc6a4d3bd13de92c83245e8cfe1b3810886271580f com.ulanzi.ulanzigimp.ulanziPlugin/resources/export-as.png
e75c9b97b6ed4f10945c43638129dff364e079069551714536b85b887b03fdb0 com.ulanzi.ulanzigimp.ulanziPlugin/resources/export.png
13230a54e358db66095a07e545d0ec62cec3fd8ea523d970e4b3b0ff30697b24 com.ulanzi.ulanzigimp.ulanziPlugin/resources/fill-background.png
0598306804fca1ca24c5533e26493f05358dc8dab9ab882d40b02082015ce81c com.ulanzi.ulanzigimp.ulanziPlugin/resources/fill-foreground.png
b401ac3ecfd20d80e15a9ad265400281300e983b910aa62a41680a4f9c25d com.ulanzi.ulanzigimp.ulanziPlugin/resources/fill-pattern.png
42bdf234132d937867e183eaef98a7bfab6ca6531a8d867d6d312bea31521a3a com.ulanzi.ulanzigimp.ulanziPlugin/resources/flip.png
f66640297230f76c0177798aa6325cb86eade0458d6fae5d340ca76c1987fa2f com.ulanzi.ulanzigimp.ulanziPlugin/resources/free-select.png
e32586b011d6b224cf4cdb91575d0fba0ac3e64f5d68ca71cb23489b5e908ba4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/fuzzy-select.png
f165be75d529885ea1bc5b1085a1c4e92681a0906d17b5797d30e2573e3b638a com.ulanzi.ulanzigimp.ulanziPlugin/resources/gimp.png
20e2d4daa9a3a365100d4b33a261af0913a27892f155bed2cd82a2458e85b1d9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/gradient.png
957c60abb61dc0f8fc02e403d1ddd4d9ce5409e4b7d23b02f96a343f75ec0daa com.ulanzi.ulanzigimp.ulanziPlugin/resources/heal.png
692f824068d328bec06ef7e4fceecf7f192bff8a874d41149233b7297e35f4ba com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-above.png
63bcce6bb2b666c9ba50b3ef59a7df000d92ad79f150257ea72d742e59f021a3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-below.png
e37649a2b42feb18c87208798272b2b9fd30c83f416af0eb7846cdf59af8d23f com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-bottom.png
812955d3f1b71bda357a7b8b1e96324e9bcda4edf67a2dfbbec29df71837e8ac com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-top.png
a99967b9983154c6e932e04552ba3e2217016129ab909fcfce1eff03649d56f9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/measure.png
4b3dc88aaccb807800167717f271433c829e7b45f65f42f1adc46f0fcafe45f5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/move.png
5a9c919d5aeaa158ab1c1671efe0fb0e1a7f00b82f497dc0cf1c57a819caca com.ulanzi.ulanzigimp.ulanziPlugin/resources/new-image.png
46686af97c0838545faa785a4291fa7f1aa9f07035b32e7a403ae96f115961df com.ulanzi.ulanzigimp.ulanziPlugin/resources/new-layer.png
8f10c5dc1564c9a7daa4d22934e9aed6274c3ace4a772a71b87dc3a71a8bd17f com.ulanzi.ulanzigimp.ulanziPlugin/resources/open-as-layers.png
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
1a5375057786251b5cb153b65d5c1a6e6697398cf2414dad2fd97db271dd2dd5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-all.png
c648c4b24ec313d707e7f56307360282efd9f12cc971b118ffd1d715ce09da4b com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-by-color.png
efb4c9debbed10c8924a0581c17c878a639b60e0301b1fdfe24bc90f56cd80a3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-invert.png
407c242465b3ab9bd5d9436cb1759ecca604f68c00d61c6cdad5541a93118cdd com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-none.png
4deb1a6c40f5a7c88eb62f1c7861103c035d5a394185ac5f59b4ee317da3d7c9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/swap-colors.png
11ad8796e2114d5da215c4bb9938abc7d1bfe8f23df34541cf17e61195484dd4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/text.png
f7c1f97c12981dcfd7a0ec9ac1ebf0ce308d37abe7f4454c064b503e426bd5e1 com.ulanzi.ulanzigimp.ulanziPlugin/resources/toggle-fullscreen.png
e67fd51414c7c8a4c7c3b642c0c69572d5cc38656f5b33196b07d324be30a389 com.ulanzi.ulanzigimp.ulanziPlugin/resources/toggle-guides.png
c16b20562d96ed3221a5e9c8126e36aee0314a33f768d807de5bdaf6c8040588 com.ulanzi.ulanzigimp.ulanziPlugin/resources/toggle-rulers.png
3ebbab2eeef967ed56ce738331544a41a71009a20cba6d438e61f0c886a98765 com.ulanzi.ulanzigimp.ulanziPlugin/resources/toggle-selection-outline.png
95ec404013f33e6567d85a62cb08b2a46d3eb29d5352ecf26a1b99d6594a6902 com.ulanzi.ulanzigimp.ulanziPlugin/resources/undo.png
49527a0272a2eda592a48b270696e5742e004794df6d2e3cbda35b571d870593 com.ulanzi.ulanzigimp.ulanziPlugin/resources/unified-transform.png
0b93d603d49d4e64d556faf9dc84871b7a9884df2feca941e77bacb0851baa44 com.ulanzi.ulanzigimp.ulanziPlugin/resources/warp.png
d222a5253b6968ba6bde95a783ee3a49a33374b0b125701e41937312e6a87af5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-100.png
23dc98d262244a44de7a18ab64ed14f152002a7cffa17628c59a3e37a35815ec com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-fit.png
b89b4b7502043be2bf78e8d0b2e0954eebc305fb999fbaef2ee42d71fb8097ed com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-in.png
1657a3288e49b8ad604319e2c99cd31ef397d4d5e6d2aff42cb390d9738b9cfe com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-out.png
82 file paths and contents match.
Same plugin identity, existing 46 action objects and catalog rows, resources and runtime; exactly 24 additions.
Manifest references and packaged SDK: 70 mappings, inactivity, and connection cases observed.
```
