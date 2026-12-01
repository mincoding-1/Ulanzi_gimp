# Phase 03 독립 설계 재감사 — gimp-retouch-navigation / WU-01

- Mode: `step_design_audit`, 세 번째 평가. 대상 WU-01(발행 WU-001).
- Subject (SHA-256): `03_step_WU-001.md` `8b5f1824e3b8446b4a843f8e3da23954593145ad7fa70f0b25d03446f91d3fb6`, `03_validation_contract.md` `aed602ba2ba8e64c20295be953416e205490af2c471961ef55ceac8517f84c6f`. 기본 계약 16행(U3 ‘창을 이미지에 맞추기’)만 `03_validation_contract_WU-001_v2.md` `aa15622ad750d9135a11cfabd4ba41806beb07703bdd639f25f8d9f9694cbb33`와 `03_validation_contract_WU-001_v3.md` `4a81008c8685f3d3d75cefbbba2f3d0bf80ca9202f07d01cdaf72f06eead218f`를 함께 적용해 대체한다.
- Basis: 승인 `01_conception.md` v1 및 `02_plan.md` v1 `5997b7d5be7a274a02224703992d23bb728e19082464b135ac7a0102df103e07`, `02_plan_review.md`의 `READY_FOR_USER_DECISION`, 현행 `_pipeline_state.json`의 사용자 Plan 승인과 제한된 Beta RUN, 제품 AGENTS → 제품 기준 → 온톨로지 → 원칙 → 아키텍처 가이드, 활성 Profile 및 Manual40/60. 직접 선행 결정은 `03_step_audit_WU-001_attempt-002.md`의 `STEP_DESIGN_NON_ACCEPTANCE`. 새 평가 계기는 크기 연동 줌의 입력 전 배제와 안정된 동일 상태에서의 결과 관찰을 추가한 기준 변경이다.
- Scope: 설계 및 관찰 기준만 판정한다. 신규 구현, 정확한 후보 ZIP, Windows/Studio·RDP·D200H 효과, 전달·베타 준비 여부는 판정하지 않는다. 새 실행·효과 권한을 부여하지 않는다.

## 근거 및 판정

- **U3 창 맞춤: 선행 P1 해소.** 제품 인벤토리와 해시가 일치하는 공식 GIMP 3.2.2 보존 아카이브(SHA-256 `6c5f8cbabe081f405633a2d32b79a08166aeb7b43c7f548391608dc0d0de71be`)를 추출 파일 생성 없이 읽었다. `app/actions/view-actions.c:88–92,151–155,322–327`에서 `Ctrl+J`는 `Ctrl+Shift+J`(이미지 배율을 창에 맞춤) 및 `F11`과 별개다. `app/actions/view-commands.c:1140–1149` → `app/display/gimpdisplayshell-scale.c:868–904` → `app/display/gimpimagewindow.c:1582–1691`은 활성 셸의 현재 배율 이미지와 창 장식 치수로 크기를 계산한다. v2의 화면 한도·상태바 최소 너비 전제 및 양축 측정은 이 경로에 맞는다. 두 크기별로 서로 다른 표시 영역이 각 이미지 경계에 맞아야 하므로 고정 임의 크기, 최대화·전체화면, 줌만 변경, 무반응은 양성이 아니다. ±4px는 동일 스크린샷 좌표에서의 측정 허용치로, GIMP의 보장치가 아니다.
- `app/display/gimpdisplayshell.c:707–726,1254–1266`에서 해당 표시 셸의 ‘Zoom image when window size changes’ 토글은 `zoom_on_resize`에 직접 대응한다. `app/display/gimpdisplayshell-callbacks.c:137–176,252–280`에서 할당 변경 후 프레임 콜백이 이 값이 참일 때만 선행 P1의 대각선 비율 줌을 적용한다. v3 5행은 두 이미지 각각의 키보드·D200H 입력 직전에 실제 시험 대상에서 이 옵션이 꺼졌음을 확인·기록하도록 하므로 그 경로를 배제한다. 켜졌거나 확인 불가한 상태에는 판정을 부여하지 않는다. v3 6행은 창 조절과 캔버스 다시 그리기가 끝난 뒤 동일 최종 상태의 배율 표시와 표시 영역·이미지 경계가 100% 유지 및 양축 맞춤을 동시에 입증하도록 한다. 변경 전의 100%와 변경 후의 경계를 조합하거나 중간 프레임으로 통과시킬 수 없고, 불안정·관찰 불가는 재입력 없이 미확인이다. v2의 창 모드 유지와 나머지 전제도 살아 있다. 이는 소스에 근거한 설계 판단이며 실제 창 관리자나 원격 입력의 관찰은 아니다.
- **효과 경계:** v3의 일시 해제·원래 값 복원은 사용자가 폐기용 시험 창에서 수동으로 수행할 수 있는 준비·정리이며 플러그인 동작이 아니다. 소스상 토글을 다시 켜면 조건에 따라 시험 창에서 이미지 맞춤 줌이 발생할 수 있으나, 이는 입력 결과를 판정한 뒤 옵션 값을 복원하는 과정이며 문서 편집이나 제품 효과가 아니다. Step DS-01/02의 기존 단축키 요청만, 상태 읽기·설정 변경·브리지·자동 재시도 없음과 승인 Plan의 수동 교체·중단·복구 범위는 그대로다.
- **U1/U2 및 나머지 U3:** Step, 기본 계약, v2, 승인 Plan의 해시가 직전과 같고 v3의 적용은 창 맞춤 입력 조건과 관찰 시점에 한정된다. 기준 ZIP SHA-256 `0f660bcd874ad51079fc074ded2b706db3a858af9ac542831dcf1d4427999688`을 다시 대조했다. 단일 설치 루트, 매니페스트 70개 액션, 현행 제품과 기준 ZIP의 카탈로그·HTML·JS·71개 PNG 바이트 일치를 확인했다. 현행 `plugin/app.js`는 `onRun`의 매핑 UUID와 WebSocket `OPEN`에서만 핫키를 요청한다. 인벤토리 CSV 해시 `b20a4f5b0f5260ad8b2acbf34f1ae02b839321a28fe034d0bc5cb460fc195a2f`도 선행과 같다. 이 동일성과 국소 변경 범위에 근거해 선행 직접 관찰 중 기본 키 매핑, 도구·조절·지정 줌·중앙 이동·강제 이력 대조·검색·레이어 패널에 대한 판단을 재사용한다. 기존 70개 보존 및 승인 26개만 추가하는 ZIP 비교(U1), 독립 기대값에 의한 96개 실행과 비실행·연결 실패·복구 계측(U2), 정확한 ZIP/경로와 재배치 전 슬롯 비교 및 무해한 기존 버튼 양성 대조 후 신규 26개 입력원별 검증(U3)은 유지된다. 이전판 사용자 보고와 정적 소스는 이 후보의 실기기 증거가 아니다.

차단 발견 없음. 선행 P1은 이 조합에서 해소됐으며 선행 기록은 그대로 보존한다.

**Disposition: `STEP_DESIGN_PASS`**

다음 책임: Main(Lead Engineer)이 승인 Plan 및 위 설계·검증 기준으로 Phase 04의 직접 구현과 개발 검증을 진행하고, 정확한 후보와 계측 근거로 독립 WU 감사를 요청한다. Phase 05의 최종 관찰과 Phase 06의 실제 경로 검증은 완료되지 않았다.

Inspector 스크래치·잔류 프로세스 없음(`host:.work/gimp-retouch-navigation/inspector/step-v3` 미생성). 읽은 `host:.work/gimp-shortcut-inventory/lead-engineer/v1/gimp-3.2.2.tar.xz` 및 `host:.work/gimp-compositing-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.4.0-beta1.zip`은 Main 소유이며 변경하지 않았다. 소스 재현·기준판 회귀와 선행 Work의 참조 의무가 끝나고 필요한 근거를 보존한 뒤 Main이 정리할 수 있다. 이 결정 외 제품/상태 편집, 설치, Windows·장치·사용자 폴더 접근, 전달은 하지 않았다.
