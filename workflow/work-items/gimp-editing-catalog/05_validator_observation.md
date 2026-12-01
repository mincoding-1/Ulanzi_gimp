# Validator 관찰 — 0.3.0-beta1 최종 ZIP

## 관찰 식별

- Phase 05, WU-01 (발행 표기 WU-001). Main 요청: [`05_request.md`](05_request.md) 8–26행의 단일 Bash 블록. 실행 범위: C1/C2.
- 승인 근거: [`02_plan.md`](02_plan.md) v1 및 [`_pipeline_state.json`](_pipeline_state.json)의 후속 사용자 승인. 적용 문서: [`03_step_WU-001.md`](03_step_WU-001.md), [`03_validation_contract_WU-001_v2.md`](03_validation_contract_WU-001_v2.md)와 그에 따라 유지된 [`03_validation_contract.md`](03_validation_contract.md)의 C1/C2, [`04_impl_audit_WU-001_attempt-002.md`](04_impl_audit_WU-001_attempt-002.md), 제품 `AGENTS.md` 및 `docs/build.md`.
- 호스트: `/home/ubuntu/dev/Ulanzi_Plugins/gimp`. 아래 `host:`는 이 경로 기준이다. 제품 명령 cwd: `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`.
- 후보: `host:.work/gimp-editing-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip`, SHA-256 `ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23`.
- 기준: `host:.work/gimp-workflow-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.2.0-beta1.zip`, SHA-256 `26f337436b964c8b1045d7c0dce05f77628c3150bdb8333d410798a1ebd89724`.
- 소스 식별: `host:.work/gimp-editing-catalog/lead-engineer/implementation-v2/source.sha256`, SHA-256 `ade1f2c2b0a007dc849ba268734a66b097d66d696f155be28c047c296fb1c3ac`. 제품 작업 트리와 같은 디렉터리의 `source/` 스냅샷에서 각각 목록에 적힌 57개 경로를 대조했다. Git HEAD가 아니라 이 목록이 실행 소스의 식별 기준이다.
- 재생성: v2 스냅샷의 빌더, `host:.work/setup-gimp/project-foundation/initial-host/sdk/common-html`의 고정 Git 객체 `79de0b0b087546e684afd23f97223f7a7bc392da`, `/usr/bin/python3`. 검사: 제품 작업 트리의 검사 스크립트, `/usr/bin/python3`와 `/home/ubuntu/.local/bin/node`.

## 실행 관찰

요청 블록을 지정 cwd에서 변경 없이 한 번 실행했다. 바깥 셸에서 기록한 시작/종료는 각각 Unix UTC 초 `1796011904.764067` / `1796011904.945327`이며, 경과는 `0.181260`초다. 블록은 정상 종료했고 종료 코드는 `0`이다. 개별 시각이나 종료 코드는 별도로 계측하지 않았다. 아래 각 명령의 완료 및 종료 `0`은 `set -eu` 블록이 마지막 명령까지 실행되어 `0`으로 반환한 결과에 근거한다.

| 요청 위치 | 실행 | 대상과 원시 결과 |
|---|---|---|
| 16–18행 | 완료 | 후보·기준 ZIP 및 v2 소스 목록 각각 `OK` 출력 |
| 19–20행 | 완료 | 제품 cwd, v2 스냅샷 순서로 목록 대조; `--quiet` 출력 없음 |
| 21–23행 | 완료 | 지정 `O`를 새로 만들고 스냅샷에서 `O/regenerated.zip` 생성; 출력 없음 |
| 24행 | 완료 | 후보와 재생성본 비교 및 후보 추출; 내부 경로별 해시 58행과 일치 개수 출력 |
| 25행 | 완료 | 0.2.0 기준본과 후보 대조; 동일 제품 식별자, 기존 38개 액션 객체·카탈로그 행, 자산·런타임 및 8개 추가를 도구가 보고 |
| 26행 | 완료 | 후보 추출본의 HTML이 참조하는 SDK 및 플러그인 스크립트를 Node VM에서 실행; 46개 매핑, 비실행 및 연결 사례를 도구가 보고 |

요청 실행 완결성: `complete`. 요청 블록에서 미실행 항목 없음. 재시도·대체·수정 없음.

## 범위와 한계

- ZIP 대조는 내부 경로와 바이트를 대상으로 하며 ZIP 컨테이너 메타데이터는 비교하지 않았다. 소스 대조는 목록에 적힌 경로만 대상으로 한다. 런타임 버전은 이 블록에서 별도 조회하지 않았다.
- C2는 실제 추출본의 스크립트와 모의 WebSocket을 사용한다. 실 Studio 연결이나 실제 키 전송이 아니다. 배치 보존, Windows 키 해석(기호 및 Page Up/Down 포함), D200H 입력 및 `mstsc`를 통한 GIMP 편집 결과는 관찰하지 않았다. C3·DEP 및 사용자 폴더는 요청 범위 밖이다.
- 전달 발생 정보: `NOT_ATTEMPTED` (Main의 `05_request.md` 3행). Validator는 전달, 설치, 게시, 실기기 조작, 외부 쓰기 또는 State 변경을 수행하지 않았다.

## 원시 출력

```text
Observation start (Unix UTC seconds): 1796011904.764067
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-editing-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip: OK
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-workflow-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.2.0-beta1.zip: OK
/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/gimp-editing-catalog/lead-engineer/implementation-v2/source.sha256: OK
ef2e4f9ef43aa4b3a0891452a46526a1bda7ed8cf0c626c2ea447af2147252b6 com.ulanzi.ulanzigimp.ulanziPlugin/catalog/actions.json
c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4 com.ulanzi.ulanzigimp.ulanziPlugin/libs/LICENSE
4d6581c19e34379cf28f4c56835545a81f8c036e4395f40f1e449debdb57302e com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/constants.js
1167eaf1c4dce87942186bd35042851a3925ba8f19932dbd42e8050f991027c5 com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/eventEmitter.js
3b6948510c2136d8e58c9337682fbcd7d02aad8d67a5befa7bd1691e897aaae2 com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/timers.js
ebd369d1616ef77d93701ecd0ddf95f0c1dc1e4e248aa6c3e3db5f68d250112b com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/ulanziApi.js
6f13551f6e2d771401e2ddf8763d22d692b5ecfc0dd2ddcaa4ddde5e7274691e com.ulanzi.ulanzigimp.ulanziPlugin/libs/js/utils.js
415caa505991113cf2b14a295ebeee3466669a0079fd9e5dc4116fa01ab15d4b com.ulanzi.ulanzigimp.ulanziPlugin/manifest.json
cc845b9bbe4f62567c2a7de9ce1c31d06579721ab04c2ddb6089929b7cfabc26 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/actions.js
4ef660836f900c72e5bbb249be8d1b21c69b545d1dca11cc1ca85728abacfb79 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/app.html
5a0204f5dd5058c06e4e96c93f6f1eb15015c0157d17edfedd3e4e9d79208c14 com.ulanzi.ulanzigimp.ulanziPlugin/plugin/app.js
e07256264ed4914d12883bab5c44989565f0b47ebc48cff3d893c2e9721e3433 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-opacity-decrease.png
9c8d08c2662e48ed80114f24f76f733d00c4bf256e25397a809217afbcc6dbbd com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-opacity-increase.png
73a4c007f4b35b4a70464514b7a8392b425c5007e7a839993cd7dbaa54d466c0 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-decrease.png
6e86fe04c7381c2f477e6672780a6c20740204d8d42b31441a2eb63232eff318 com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-increase.png
6dee3c0579377d588815242b4411c55b167c1df9c04482f14a9fb948f30c206d com.ulanzi.ulanzigimp.ulanziPlugin/resources/brush-size-reset.png
aea15c487ae4d869127e7bb372d03783d6aa12999f643234163b12df846cc40c com.ulanzi.ulanzigimp.ulanziPlugin/resources/bucket-fill.png
a59042057792d8a87f494907712a72ba809212db32abb5508bbc084e4cd89dff com.ulanzi.ulanzigimp.ulanziPlugin/resources/color-picker.png
b4a4463e5abee51cb9c7e513597f543ce6a64dc47ed639fc670fdf343ae654db com.ulanzi.ulanzigimp.ulanziPlugin/resources/copy.png
2529f91d20d187cab88b2cb955d4c20f29cf0db9071d6df53ba0cef9369da6d3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/crop.png
7d7562d88011a311fd6de8dea1e16afde3821999772fedd7d6989cc2cdc9fb79 com.ulanzi.ulanzigimp.ulanziPlugin/resources/cut.png
78a2c167ffc4194ee8bf8d186e52d468be6b50fa8c4e45071846c35c3bada7 com.ulanzi.ulanzigimp.ulanziPlugin/resources/default-colors.png
9d790cc865618158b13e5fee204266849b8caff62f898119f3fb065248ddd059 com.ulanzi.ulanzigimp.ulanziPlugin/resources/duplicate-layer.png
4b46ff707990f16c96eb1fca9404fd667599ac7738a7ba20295d853386c03c2e com.ulanzi.ulanzigimp.ulanziPlugin/resources/ellipse-select.png
d6aff78127cd8d5d7cef7c9fa01f2a3fbff52a9baecbf480f72e7b6c6ba16058 com.ulanzi.ulanzigimp.ulanziPlugin/resources/eraser.png
2e0cdd5a57587ecd05d8afcc6a4d3bd13de92c83245e8cfe1b3810886271580f com.ulanzi.ulanzigimp.ulanziPlugin/resources/export-as.png
e75c9b97b6ed4f10945c43638129dff364e079069551714536b85b887b03fdb0 com.ulanzi.ulanzigimp.ulanziPlugin/resources/export.png
f66640297230f76c0177798aa6325cb86eade0458d6fae5d340ca76c1987fa2f com.ulanzi.ulanzigimp.ulanziPlugin/resources/free-select.png
e32586b011d6b224cf4cdb91575d0fba0ac3e64f5d68ca71cb23489b5e908ba4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/fuzzy-select.png
f165be75d529885ea1bc5b1085a1c4e92681a0906d17b5797d30e2573e3b638a com.ulanzi.ulanzigimp.ulanziPlugin/resources/gimp.png
20e2d4daa9a3a365100d4b33a261af0913a27892f155bed2cd82a2458e85b1d9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/gradient.png
692f824068d328bec06ef7e4fceecf7f192bff8a874d41149233b7297e35f4ba com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-above.png
63bcce6bb2b666c9ba50b3ef59a7df000d92ad79f150257ea72d742e59f021a3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/layer-select-below.png
4b3dc88aaccb807800167717f271433c829e7b45f65f42f1adc46f0fcafe45f5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/move.png
5a9c919d5aeaa158ab1c1671efe0fb0e1a7a1f00b82f497dc0cf1c57a819caca com.ulanzi.ulanzigimp.ulanziPlugin/resources/new-image.png
46686af97c0838545faa785a4291fa7f1aa9f07035b32e7a403ae96f115961df com.ulanzi.ulanzigimp.ulanziPlugin/resources/new-layer.png
88dfa80dd293d18a14904af76ea7aea382354819d3a6ea3f275b6c8ada95f9ca com.ulanzi.ulanzigimp.ulanziPlugin/resources/open.png
360ae13ff1f5097077e2399107f4a983172051035e643e21c91a5dd230a55883 com.ulanzi.ulanzigimp.ulanziPlugin/resources/paintbrush.png
b87108d88d6c5cff067914af954ce8801fc7e561eab619bc655e6ff2571d22b9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/paste.png
e4e51ca7f5463cb16904b09b0ce7bee1f551ba1493ca64353b16c6fc64 com.ulanzi.ulanzigimp.ulanziPlugin/resources/pencil.png
4accac8ad4a40ebf9deba64f1305786ff7ab46331b10710c6957ab130a64969d com.ulanzi.ulanzigimp.ulanziPlugin/resources/quick-mask.png
fa1a878a58fe7952cefe647559198b6e1038c037bcf623e1d527be7fec06bd06 com.ulanzi.ulanzigimp.ulanziPlugin/resources/rectangle-select.png
94dcc4d780a884ea63cf1f02fecb0a3c0664ccc56076ee5aba6c9c13181f4db5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/redo.png
42a40e5067b9d1c9524bb9a43c04c96bcbcf1754339f03c05b7c86b377ee1dee com.ulanzi.ulanzigimp.ulanziPlugin/resources/rotate.png
c66fddd3ed27347c571ea5bcfb502cda35cd551bfa5ea63e19f9e7f4a289e5a6 com.ulanzi.ulanzigimp.ulanziPlugin/resources/save-as.png
0de8725f0dc182f6c5df9a4baca86ecebb9f0f442073322b8f04c7117 com.ulanzi.ulanzigimp.ulanziPlugin/resources/save.png
91f361089e12bfb19760ecf024b2a343c64f9d83169b47fb22db211e548eb95b com.ulanzi.ulanzigimp.ulanziPlugin/resources/scale.png
1a5375057786251b5cb153b65d5c1a6e6697398cf2414dad2fd97db271dd2dd5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-all.png
efb4c9debbed10c8924a0581c17c878a639b60e0301b1fdfe24bc90f56cd80a3 com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-invert.png
407c242465b3ab9bd5d9436cb1759ecca604f68c00d61c6cdad5541a93118cdd com.ulanzi.ulanzigimp.ulanziPlugin/resources/select-none.png
4deb1a6c40f5a7c88eb62f1c7861103c035d5a394185ac5f59b4ee317da3d7c9 com.ulanzi.ulanzigimp.ulanziPlugin/resources/swap-colors.png
11ad8796e2114d5da215c4bb9938abc7d1bfe8f23df34541cf17e61195484dd4 com.ulanzi.ulanzigimp.ulanziPlugin/resources/text.png
3ebbab2eeef967ed56ce738331544a41a71009a20cba6d438e61f0c886a98765 com.ulanzi.ulanzigimp.ulanziPlugin/resources/toggle-selection-outline.png
95ec404013f33e6567d85a62cb08b2a46d3eb29d5352ecf26a1b99d6594a6902 com.ulanzi.ulanzigimp.ulanziPlugin/resources/undo.png
d222a5253b6968ba6bde95a783ee3a49a33374b0b125701e41937312e6a87af5 com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-100.png
23dc98d262244a44de7a18ab64ed14f152002a7cffa17628c59a3e37a35815ec com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-fit.png
b89b4b7502043be2bf78e8d0b2e0954eebc305fb999fbaef2ee42d71fb8097ed com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-in.png
1657a3288e49b8ad604319e2c99cd31ef397d4d5e6d2aff42cb390d9738b9cfe com.ulanzi.ulanzigimp.ulanziPlugin/resources/zoom-out.png
58 file paths and contents match.
Same plugin identity, existing 38 action objects and catalog rows, resources and runtime; exactly 8 additions.
Manifest references and packaged SDK: 46 mappings, inactivity, and connection cases observed.
Observation end (Unix UTC seconds): 1796011904.945327
Observation exit: 0
```

## 자원 인계 및 정리 범위

- 이번 실행의 생성물은 `host:.work/gimp-editing-catalog/validator/integration-v1/` 내 `regenerated.zip`과 `extracted/`다. 원시 출력과 대상 식별은 이 보고서에 보존한다. `05_request.md` 5행에 따라 이 보고서를 저장한 뒤 위 실행 디렉터리만 정리한다. 상위 `validator/`는 정리 범위 밖이다.
- 후보 ZIP, 기준 ZIP, v2 목록·스냅샷 및 Foundation에서 인계된 SDK는 위 식별 경로에 그대로 있다. 소유자는 Main이며, 필요한 증거를 보존하고 해당 Work 및 선행 Work의 검증·전달 의존성이 끝날 때 별도 권한에 따라 정리할 자원이다.
