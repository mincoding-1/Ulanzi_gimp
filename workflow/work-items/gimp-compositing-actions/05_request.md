# Main 관찰 요청 — 0.4.0-beta1 최종 ZIP

승인 `02_plan_v5.md` U1/U2, `03_validation_contract_WU-001_v2.md`, `04_impl_audit_WU-001_attempt-002.md` 및 제품 AGENTS와 빌드 안내를 적용한다. 베타 전달 `NOT_ATTEMPTED`; Windows·장치·사용자 폴더는 범위 밖이다.

제품 cwd `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`에서 아래 단일 Bash 블록을 정확히 한 번 실행한다. 대체·재시도 없음. 쓰기는 지정 `O`와 필요 시 상위 validator 디렉터리 생성, 새 Work 보고서 `05_validator_observation.md`만 허용한다. 실행 시간·종료·완결성·원시 출력과 한계를 보고서에 보존한 후 이 요청이 생성한 `O`만 정리한다. 기존 경로는 읽기 전용이다.

```bash
set -eu
H=/home/ubuntu/dev/Ulanzi_Plugins/gimp
R="$H/.work/gimp-compositing-actions/lead-engineer"
O="$H/.work/gimp-compositing-actions/validator/integration-v1"
S="$H/.work/setup-gimp/project-foundation/initial-host/sdk/common-html"
B="$H/.work/gimp-editing-catalog/lead-engineer/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip"
Z="$R/implementation-v1/Ulanzi_gimp-0.4.0-beta1.zip"
L="$R/implementation-v2/source.sha256"
printf '%s  %s\n' 0f660bcd874ad51079fc074ded2b706db3a858af9ac542831dcf1d4427999688 "$Z" | sha256sum -c -
printf '%s  %s\n' ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23 "$B" | sha256sum -c -
printf '%s  %s\n' 41a61845a5bba2b56a216102d6ddd0a064b0c02598ac53d5f1e1a9f5cb327a0d "$L" | sha256sum -c -
sha256sum --quiet -c "$L"
(cd "$R/implementation-v2/source" && sha256sum --quiet -c "$L")
mkdir -p "$(dirname "$O")"
mkdir "$O"
(cd "$R/implementation-v2/source" && /usr/bin/python3 scripts/build-plugin.py --sdk "$S" --output "$O/regenerated.zip")
/usr/bin/python3 scripts/check-zip.py "$Z" "$O/regenerated.zip" "$O/extracted"
/usr/bin/python3 scripts/check-update.py "$B" "$Z"
/home/ubuntu/.local/bin/node scripts/test-plugin.mjs "$O/extracted/com.ulanzi.ulanzigimp.ulanziPlugin"
```
