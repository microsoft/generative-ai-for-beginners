# Ferramentas do repositório

## Exportar o currículo para PDF

Use Node.js 22 ou posterior. Na raiz do repositório, execute:

```shell
npm ci
npm run pdf:install
npm run convert
```

No Linux, o Playwright também pode exigir dependências de sistema do navegador. Instale-as
com `npx playwright install --with-deps chromium`.

O conversor lê os links dos capítulos em Markdown em `docs/_sidebar.md`, na ordem,
e grava `pdf/readme.pdf`. Edite `docsifytopdf.js` para alterar os arquivos de conteúdo,
o caminho de saída, as margens de impressão ou o modo de mídia. As imagens relativas dos capítulos são resolvidas a partir
dos diretórios originais. O HTML temporário é sempre removido, inclusive em caso de falha.

A exportação usa Markdown-it e o Chromium do Playwright em vez da cadeia de ferramentas obsoleta
docsify-to-pdf. O JavaScript no documento renderizado é desativado.

## Dependências das lições de TypeScript

Os aplicativos das lições de TypeScript exigem Node.js 20 ou 22 ou posterior. Eles substituem temporariamente
apenas a dependência minimatch do nodemon pela versão 11, porque o nodemon 3.1.14
ainda solicita a versão 10. Mantenha todas as cópias bloqueadas do minimatch na versão 11.0.10 ou
posterior, incluindo a dependência transitiva do glob, que não é coberta pela substituição do nodemon. As versões
11.0.6 a 11.0.9 são afetadas por
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Remova a substituição quando o nodemon passar a oferecer suporte a uma versão corrigida do minimatch.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->