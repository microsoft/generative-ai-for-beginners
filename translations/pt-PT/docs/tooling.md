# Ferramentas do repositório

## Exportar o currículo para PDF

Utilize Node.js 22 ou posterior. Na raiz do repositório, execute:

```shell
npm ci
npm run pdf:install
npm run convert
```

No Linux, o Playwright também poderá necessitar de dependências do sistema para o navegador. Instale-as
com `npx playwright install --with-deps chromium`.

O conversor lê as ligações para os capítulos Markdown em `docs/_sidebar.md`, pela ordem,
e escreve em `pdf/readme.pdf`. Edite `docsifytopdf.js` para alterar os ficheiros de conteúdo,
o caminho de saída, as margens de impressão ou o modo de media. As imagens relativas dos capítulos são resolvidas a partir dos
respetivos diretórios originais. O HTML temporário é sempre removido, mesmo em caso de falha.

A exportação utiliza Markdown-it e o Chromium do Playwright, em vez da cadeia de ferramentas docsify-to-pdf descontinuada. O JavaScript no documento apresentado está desativado.
O JavaScript no documento apresentado está desativado.

## Dependências das lições de TypeScript

As aplicações das lições de TypeScript requerem Node.js 20 ou 22 e posteriores. Substituem temporariamente
apenas a dependência minimatch do nodemon pela versão 11, porque o nodemon 3.1.14
continua a solicitar a versão 10. Mantenha todas as cópias bloqueadas de minimatch na versão 11.0.10 ou
posterior, incluindo a dependência transitiva do glob, que a substituição do nodemon não
abrange. As versões 11.0.6 a 11.0.9 são afetadas por
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Remova a substituição quando o nodemon passar a suportar uma versão corrigida do minimatch a montante.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->