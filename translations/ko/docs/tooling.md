# 저장소 도구

## 커리큘럼을 PDF로 내보내기

Node.js 22 이상을 사용하세요. 저장소 루트에서 다음을 실행하세요:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linux에서는 Playwright에 브라우저 시스템 종속성이 필요할 수도 있습니다. 해당 종속성을 설치하려면
다음 명령어를 `npx playwright install --with-deps chromium` 실행하세요.

변환기는 `docs/_sidebar.md`에 있는 Markdown 장 링크를 순서대로 읽고,
그다음 `pdf/readme.pdf`를 생성합니다. `docsifytopdf.js`를 수정하여 내용 파일,
출력 경로, 인쇄 여백 또는 미디어 모드를 변경하세요. 상대 경로로 지정된 장 이미지는 원래 디렉터리를 기준으로 찾습니다.
임시 HTML은 실패한 경우에도 항상 삭제됩니다.

내보내기에는 폐기된
docsify-to-pdf 도구 체인 대신 Markdown-it과 Playwright의 Chromium을 사용합니다. 렌더링된 문서에서는 JavaScript가 비활성화됩니다.

## TypeScript 레슨 종속성

TypeScript 레슨 앱에는 Node.js 20 또는 22 이상이 필요합니다. 앱은 일시적으로
nodemon의 minimatch 종속성만 11.0.8 이상으로 재정의합니다. 그 이유는
nodemon 3.1.14가 여전히 취약한 10 버전을 요청하기 때문입니다. 다음 경우 재정의를 제거하세요:
nodemon이 업스트림에서 패치된 minimatch 버전을 지원할 때.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->