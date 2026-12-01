# Main 관찰 요청 — 0.2.0-beta1 최종 ZIP

근거: 승인 Plan v1의 U1/U2, `03_validation_contract_WU-001_v2.md`가 유지하는 U1/U2, `04_impl_audit_WU-001_attempt-002.md`, 제품 `AGENTS.md`와 `docs/build.md`. 베타 전달 `NOT_ATTEMPTED`; Windows·장치·사용자 폴더는 대상이 아니다.

제품 cwd `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`에서 다음 전체 Bash 블록을 그대로 한 번 실행한다. 불일치가 있으면 종료하며 대체·재시도하지 않는다. 쓰기는 아래 `O`와 그 상위 validator 디렉터리 생성 및 제품 Work의 새 `05_validator_observation.md`만 허용한다. 보고서에 원시 결과를 보존하고 이번 요청이 실제로 생성한 `O`만 정리한다. 기존 경로와 자료는 건드리지 않는다. 실행 시간·완료·종료와 직접 한계·잔여 자료를 보고한다.

```bash
set -eu
H=/home/ubuntu/dev/Ulanzi_Plugins/gimp
R="$H/.work/gimp-workflow-actions/lead-engineer"
O="$H/.work/gimp-workflow-actions/validator/integration-v1"
S="$H/.work/setup-gimp/project-foundation/initial-host/sdk/common-html"
B="$H/.work/gimp-basic-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.1.0-beta1.zip"
Z="$R/implementation-v1/Ulanzi_gimp-0.2.0-beta1.zip"
L="$R/implementation-v2/source.sha256"
printf '%s  %s\n' 26f337436b964c8b1045d7c0dce05f77628c3150bdb8333d410798a1ebd89724 "$Z" | sha256sum -c -
printf '%s  %s\n' 094432e797bba9bcb3435e6234716733cb5b550276e35349db8b067df649425b "$B" | sha256sum -c -
printf '%s  %s\n' 7b963affe53dbd57200e8c8a34cce878e56fc459c5a3b7ff88e5cca2249530f9 "$L" | sha256sum -c -
sha256sum --quiet -c "$L"
(cd "$R/implementation-v2/source" && sha256sum --quiet -c "$L")
mkdir -p "$(dirname "$O")"
mkdir "$O"
(cd "$R/implementation-v2/source" && /usr/bin/python3 scripts/build-plugin.py --sdk "$S" --output "$O/regenerated.zip")
/usr/bin/python3 scripts/check-zip.py "$Z" "$O/regenerated.zip" "$O/extracted"
/usr/bin/python3 scripts/check-update.py "$B" "$Z"
/home/ubuntu/.local/bin/node scripts/test-plugin.mjs "$O/extracted/com.ulanzi.ulanzigimp.ulanziPlugin"
```
