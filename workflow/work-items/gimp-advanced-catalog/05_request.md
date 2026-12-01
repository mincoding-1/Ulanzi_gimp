# Phase 05 — 0.6.0-beta1 최종 ZIP 관찰 요청

적용 근거: 승인 `02_plan_v2.md` U1/U2, `03_validation_contract.md`, `04_impl_audit_WU-001_attempt-002.md`, 제품 AGENTS와 `docs/build.md`. 전달 `NOT_ATTEMPTED`. Windows·장치·사용자 폴더는 범위 밖이다.

제품 cwd `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`에서 다음 Bash 블록을 그대로 한 번 실행한다. 대체·재시도 없음. 쓰기는 아래 `O` 및 필요한 상위 디렉터리 생성과 새 Work 보고서 `05_validator_observation.md`만 허용한다. 원시 출력·실행 시각·종료·완결성·한계를 보고서에 보존한 후 이번 요청에서 생성한 `O`만 정리한다.

```bash
set -eu
H=/home/ubuntu/dev/Ulanzi_Plugins/gimp
R="$H/.work/gimp-advanced-catalog/lead-engineer"
O="$H/.work/gimp-advanced-catalog/validator/integration-v1"
S="$H/.work/setup-gimp/project-foundation/initial-host/sdk/common-html"
B="$H/.work/gimp-retouch-navigation/lead-engineer/implementation-v2/Ulanzi_gimp-0.5.0-beta1.zip"
Z="$R/implementation-v1/Ulanzi_gimp-0.6.0-beta1.zip"
L="$R/implementation-v2/source.sha256"
printf '%s  %s\n' 651633cea485447ff6f0d442fad05a1eb398b7381851b08fecafbfdbff1c8703 "$Z" | sha256sum -c -
printf '%s  %s\n' 84d5109af2ce0686854945362c46a261f4e740e8f0445eb1603ad3cda8506272 "$B" | sha256sum -c -
printf '%s  %s\n' 6241ca0480eb7c552eb0af22f3d3293e200075a7fc483b710a1a5ec413ac7c05 "$L" | sha256sum -c -
sha256sum --quiet -c "$L"
(cd "$R/implementation-v2/source" && sha256sum --quiet -c "$L")
mkdir -p "$(dirname "$O")"
mkdir "$O"
(cd "$R/implementation-v2/source" && /usr/bin/python3 scripts/build-plugin.py --sdk "$S" --output "$O/regenerated.zip")
/usr/bin/python3 scripts/check-zip.py "$Z" "$O/regenerated.zip" "$O/extracted"
/usr/bin/python3 scripts/check-update.py "$B" "$Z"
/home/ubuntu/.local/bin/node scripts/test-plugin.mjs "$O/extracted/com.ulanzi.ulanzigimp.ulanziPlugin"
```
