# 패키지 만들기 및 검사

제품 Git 루트에서 실행합니다. Python 표준 라이브러리, Git, Node.js만 검사·빌드에 필요합니다. Windows 사용자에게 Python이나 Node.js를 설치할 필요는 없습니다.

`SDK`에는 `common-html` 로컬 Git 저장소 경로를 지정합니다. 호스트의 [개발 환경 안내](../AGENTS.md)에 적힌 체크아웃을 사용하거나 [공식 common-html](https://github.com/UlanziTechnology/plugin-common-html)에서 준비합니다. 빌더는 `79de0b0b087546e684afd23f97223f7a7bc392da`의 Git 객체에서 필요한 스크립트와 라이선스를 읽습니다. 아이콘은 제품 `resources/`의 PNG를 사용합니다.

```sh
SDK=/home/ubuntu/dev/Ulanzi_Plugins/gimp/.work/setup-gimp/project-foundation/initial-host/sdk/common-html
# OUT은 이미 만든 비어 있는 작업 디렉터리로 지정.
/usr/bin/python3 scripts/build-plugin.py --sdk "$SDK" --output "$OUT/candidate.zip"
/usr/bin/python3 scripts/build-plugin.py --sdk "$SDK" --output "$OUT/regenerated.zip"
/usr/bin/python3 scripts/check-zip.py "$OUT/candidate.zip" "$OUT/regenerated.zip" "$OUT/extracted"
/home/ubuntu/.local/bin/node scripts/test-plugin.mjs "$OUT/extracted/com.ulanzi.ulanzigimp.ulanziPlugin"
/usr/bin/python3 scripts/check-update.py "$BASELINE_ZIP" "$OUT/candidate.zip"
```

최종 검사 시 `candidate.zip` 자리에 **실제 전달할 ZIP**을 넣고, 식별한 최종 소스 스냅샷에서 재생성합니다. 검사 도구는 ZIP 내부 경로·바이트 일치, 매니페스트 참조와 묶인 SDK의 이벤트·전송을 확인합니다. Studio에서 액션이 보이는지, Windows가 실제 키를 생성하는지, `mstsc`에서 GIMP에 도달하는지는 확인하지 않습니다.

`BASELINE_ZIP`은 이전 배포본 `Ulanzi_gimp-0.5.0-beta1.zip`(SHA-256 `84d5109af2ce0686854945362c46a261f4e740e8f0445eb1603ad3cda8506272`)의 로컬 경로입니다. `check-update.py`는 0.6.0 통합판이 기존 식별자·96개 액션·리소스를 보존하고 승인된 23개만 추가했는지 확인합니다. 버튼 배치 확인은 [0.6.0 교체 시험](advanced-catalog-test.md)을 따릅니다.
