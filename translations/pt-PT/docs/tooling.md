# Ferramentas do repositório

## Exportar o currículo para PDF

Utilize Node.js 22 ou posterior. Na raiz do repositório, execute:

```shell
npm ci
npm run pdf:install
npm run convert
```

No Linux, o Playwright também poderá necessitar de dependências de sistema do navegador. Instale-as
com `npx playwright install --with-deps chromium`.

O conversor lê, pela ordem, as ligações dos capítulos em Markdown em `docs/_sidebar.md`,
e escreve em `pdf/readme.pdf`. Edite `docsifytopdf.js` para alterar os ficheiros de conteúdo,
o caminho de saída, as margens de impressão ou o modo de media. As imagens relativas dos capítulos são resolvidas a partir
dos respetivos diretórios originais. O HTML temporário é sempre removido, mesmo em caso de falha.

A exportação utiliza Markdown-it e o Chromium do Playwright, em vez da cadeia de ferramentas
docsify-to-pdf, que foi descontinuada. O JavaScript no documento renderizado está desativado.

## Dependências das lições de TypeScript

As aplicações das lições de TypeScript necessitam do Node.js 20 ou 22 e versões posteriores. Substituem temporariamente
apenas a dependência minimatch do nodemon pela versão 11.0.8 ou posterior, porque
o nodemon 3.1.14 ainda solicita a versão 10, que é vulnerável. Remova a substituição quando
o nodemon suportar uma versão corrigida do minimatch a montante.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->