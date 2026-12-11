# 저장소 도구

## 커리큘럼을 PDF로 내보내기

Node.js 22 이상을 사용하세요. 저장소 루트에서 다음을 실행하세요:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linux에서는 Playwright에 브라우저 시스템 종속성이 필요할 수도 있습니다. 이를 설치하려면 다음 명령어를
사용하세요 `npx playwright install --with-deps chromium`.

변환기는 다음 파일에 있는 Markdown 장 링크를 읽고 `docs/_sidebar.md`순서대로
다음 파일에 저장합니다 `pdf/readme.pdf`. 다음 파일을 편집하여 `docsifytopdf.js` 콘텐츠 파일,
출력 경로, 인쇄 여백 또는 미디어 모드를 변경하세요. 상대 경로로 지정된 장 이미지는
원래 디렉터리를 기준으로 확인됩니다. 실패한 경우를 포함해 임시 HTML은 항상 삭제됩니다.

내보내기에는 더 이상 사용되지 않는
docsify-to-pdf 도구 체인 대신 Markdown-it과 Playwright의 Chromium을 사용합니다. 렌더링된 문서의 JavaScript는 비활성화됩니다.

## TypeScript 강의 종속성

TypeScript 강의 앱에는 Node.js 20 또는 22 이상이 필요합니다. 일시적으로
nodemon의 minimatch 종속성만 버전 11로 재정의합니다. nodemon 3.1.14가
아직 버전 10을 요청하기 때문입니다. 잠금 파일에 포함된 모든 minimatch 버전을 11.0.10 이상으로 유지하세요.
여기에는 glob의 전이 종속성도 포함됩니다. nodemon 재정의로는 이 종속성을
해결할 수 없습니다. 11.0.6부터 11.0.9까지의 버전은 다음 보안 취약점의 영향을 받습니다:
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
nodemon이 업스트림에서 패치된 minimatch 버전을 지원하면 재정의를 제거하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->