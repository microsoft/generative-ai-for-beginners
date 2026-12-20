# リポジトリのツール

## カリキュラムをPDFにエクスポートする

Node.js 22以降を使用してください。リポジトリのルートから次を実行します：

```shell
npm ci
npm run pdf:install
npm run convert
```

Linuxでは、Playwrightにブラウザーのシステム依存関係も必要になる場合があります。それらをインストールするには
次のコマンドを実行します `npx playwright install --with-deps chromium`.

コンバーターは `docs/_sidebar.md`のMarkdown章リンクを順番に読み取り、
そして出力先 `pdf/readme.pdf`に書き出します。設定ファイル `docsifytopdf.js` を編集してコンテンツファイル、
出力先、印刷余白、またはメディアモードを変更できます。相対パスで指定された章の画像は
元のディレクトリを基準に解決されます。一時HTMLは、処理に失敗した場合も含め、必ず削除されます。

エクスポートでは、廃止された
ツールチェーンの代わりにMarkdown-itとPlaywrightのChromiumを使用します。レンダリングされたドキュメント内のJavaScriptは無効化されています。

## TypeScriptレッスンの依存関係

TypeScriptレッスンのアプリにはNode.js 20または22以降が必要です。一時的に
nodemonのminimatch依存関係のみをバージョン11にオーバーライドしています。これは、nodemon 3.1.14が
依然としてバージョン10を要求するためです。ロックファイル内のminimatchは、すべてバージョン11.0.10以降にしてください。
nodemonのオーバーライドでは対象にならない、globの推移的依存関係も含みます。バージョン11.0.6から11.0.9には
次の脆弱性の影響があります：
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
nodemonが上流で修正済みのminimatchバージョンに対応したら、オーバーライドを削除してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->