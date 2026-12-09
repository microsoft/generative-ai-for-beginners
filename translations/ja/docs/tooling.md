# リポジトリのツール

## カリキュラムを PDF にエクスポートする

Node.js 22 以降を使用してください。リポジトリのルートから次を実行します:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linux では、Playwright にブラウザーのシステム依存関係も必要になる場合があります。これらを
`npx playwright install --with-deps chromium` でインストールします。

コンバーターは `docs/_sidebar.md` 内の Markdown の章リンクを順に読み込み、
`pdf/readme.pdf` に書き込みます。`docsifytopdf.js` を編集して、コンテンツファイル、
出力先のパス、印刷余白、またはメディアモードを変更します。章内の相対画像は
元のディレクトリを基準に解決されます。一時 HTML は、失敗時も含め、常に削除されます。

エクスポートには、廃止された docsify-to-pdf ツールチェーンの代わりに Markdown-it と Playwright の Chromium を使用します。
レンダリングされたドキュメント内の JavaScript は無効化されます。

## TypeScript レッスンの依存関係

TypeScript レッスンアプリには Node.js 20 または 22 以降が必要です。脆弱なバージョン 10 を
nodemon 3.1.14 が引き続き要求するため、nodemon の minimatch 依存関係のみを一時的に
バージョン 11.0.8 以降にオーバーライドします。nodemon が上流で修正済みの minimatch バージョンをサポートしたら、
このオーバーライドを削除してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->