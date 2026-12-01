# Main 관찰 요청 05 — beta1 최종 ZIP

승인된 `02_plan.md` v2 C1/C2, `03_validation_contract_WU-001_v2.md`, `04_impl_audit_WU-001_attempt-002.md` 후속이다. 베타 전달 효과는 아직 `NOT_ATTEMPTED`. Windows와 사용자 자료는 접근 대상이 아니다.

모든 명령은 `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`에서 같은 `bash` 블록으로 한 번 실행한다. 후보·스냅샷은 읽기 전용. C1/C2 raw stdout/stderr와 종료 상태를 보고하며 오류에 대체·재시도하지 않는다. 쓰기는 아래 성명의 쓰기 루트와 지정 관찰 보고서 `workflow/work-items/gimp-basic-actions/05_validator_observation.md`(새 파일)만 허용된다. 추출본과 재생성 ZIP은 보고서에 증거를 보존한 후 assigned scratch만 정리한다. 기존 경로 또는 자료를 지우지 않는다.

```sh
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
