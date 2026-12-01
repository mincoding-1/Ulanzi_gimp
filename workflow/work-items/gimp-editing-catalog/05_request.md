# Main 관찰 요청 — 0.3.0-beta1 최종 ZIP

승인 Plan `02_plan.md` C1/C2, Step·계약 v2, `04_impl_audit_WU-001_attempt-002.md`, 제품 `AGENTS.md`와 `docs/build.md`를 적용한다. 전달 `NOT_ATTEMPTED`. Windows·실기기·사용자 폴더는 범위 밖이다.

제품 cwd `/home/ubuntu/dev/Ulanzi_Plugins/gimp/project`에서 아래 Bash 블록을 한 번 그대로 실행한다. 불일치나 실패를 대체·재시도하지 않는다. 쓰기는 아래 `O` 및 필요한 상위 validator 디렉터리 생성과 새 `workflow/work-items/gimp-editing-catalog/05_validator_observation.md`만 허용한다. 원시 결과, 소요 시간, 종료, 완결성 및 한계를 보고서에 보존한 뒤 이번에 만든 `O`만 정리한다. 기존 경로는 삭제·변경하지 않는다.

```bash
set -eu
H=/home/ubuntu/dev/Ulanzi_Plugins/gimp
R="$H/.work/gimp-editing-catalog/lead-engineer"
O="$H/.work/gimp-editing-catalog/validator/integration-v1"
S="$H/.work/setup-gimp/project-foundation/initial-host/sdk/common-html"
B="$H/.work/gimp-workflow-actions/lead-engineer/implementation-v1/Ulanzi_gimp-0.2.0-beta1.zip"
Z="$R/implementation-v1/Ulanzi_gimp-0.3.0-beta1.zip"
L="$R/implementation-v2/source.sha256"
printf '%s  %s\n' ef63a1f7bf33983f0c5fee2ad9fef02c0e42ec980010721443391353473d0a23 "$Z" | sha256sum -c -
printf '%s  %s\n' 26f337436b964c8b1045d7c0dce05f77628c3150bdb8333d410798a1ebd89724 "$B" | sha256sum -c -
printf '%s  %s\n' ade1f2c2b0a007dc849ba268734a66b097d66d696f155be28c047c296fb1c3ac "$L" | sha256sum -c -
sha256sum --quiet -c "$L"
(cd "$R/implementation-v2/source" && sha256sum --quiet -c "$L")
mkdir -p "$(dirname "$O")"
mkdir "$O"
(cd "$R/implementation-v2/source" && /usr/bin/python3 scripts/build-plugin.py --sdk "$S" --output "$O/regenerated.zip")
/usr/bin/python3 scripts/check-zip.py "$Z" "$O/regenerated.zip" "$O/extracted"
/usr/bin/python3 scripts/check-update.py "$B" "$Z"
/home/ubuntu/.local/bin/node scripts/test-plugin.mjs "$O/extracted/com.ulanzi.ulanzigimp.ulanziPlugin"
```
