# リポジトリのツール類

## カリキュラムをPDFにエクスポートする

Node.js 22以降を使用してください。リポジトリのルートから、次を実行します：

```shell
npm ci
npm run pdf:install
npm run convert
```

Linuxでは、Playwrightにブラウザーのシステム依存関係も必要になる場合があります。それらは
次のコマンドでインストールできます： `npx playwright install --with-deps chromium`.

コンバーターは `docs/_sidebar.md`に記載されたMarkdownの章リンクを順に読み取り、
そして `pdf/readme.pdf`に書き出します。設定ファイル `docsifytopdf.js` を編集すると、コンテンツファイル、出力先、印刷余白、またはメディアモードを変更できます。
相対パスの章画像は
元のディレクトリを基準に解決されます。一時HTMLは、失敗した場合も含め、常に削除されます。

このエクスポートでは、廃止された
docsify-to-pdfツールチェーンの代わりに、Markdown-itとPlaywrightのChromiumを使用します。レンダリングされたドキュメント内のJavaScriptは無効化されています。

## TypeScriptレッスンの依存関係

TypeScriptのレッスンアプリにはNode.js 20または22以降が必要です。また、
nodemonのminimatch依存関係のみを一時的にバージョン11に上書きします。これはnodemon 3.1.14が
現在もバージョン10を要求しているためです。ロックされているすべてのminimatchのコピーをバージョン11.0.10
以降に保ってください。これにはglobの推移的依存関係も含まれますが、nodemonの上書きでは
カバーされません。バージョン11.0.6から11.0.9には、次の脆弱性の影響があります：
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
nodemonが上流で修正済みのminimatchバージョンに対応したら、この上書きを削除してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->