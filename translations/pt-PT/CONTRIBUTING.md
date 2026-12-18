# Contribuir

Este projeto acolhe contribuições e sugestões. A maioria das contribuições exige que
aceite um Acordo de Licença de Contribuidor (CLA) declarando que tem o direito de
e que concede efetivamente os direitos de utilização da sua contribuição. Para obter mais informações, visite
<https://cla.microsoft.com>.

> Importante: ao traduzir texto neste repositório, certifique-se de que não utiliza tradução automática. Verificaremos as traduções através da comunidade, por isso candidate-se apenas a traduções para idiomas que domine.

Quando submeter um pull request, um bot da CLA determinará automaticamente se precisa
de fornecer uma CLA e tratará o PR de forma adequada (por exemplo, etiqueta, comentário). Basta seguir as
instruções fornecidas pelo bot. Só terá de o fazer uma vez em todos os repositórios que utilizam a nossa CLA.

## Código de Conduta

Este projeto adotou o [Código de Conduta Open Source da Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Para obter mais informações, leia as [Perguntas frequentes sobre o Código de Conduta](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ou contacte [opencode@microsoft.com](mailto:opencode@microsoft.com) se tiver outras perguntas ou comentários.

## Dúvidas ou problemas?

Não abra issues do GitHub para questões gerais de suporte, uma vez que a lista do GitHub deve ser utilizada para pedidos de funcionalidades e relatórios de erros. Assim, podemos acompanhar mais facilmente os problemas ou erros reais do código e manter a discussão geral separada do código propriamente dito.

## Erros tipográficos, problemas, erros e contribuições

Sempre que submeter alterações ao repositório Generative AI for Beginners, siga estas recomendações.

* Faça sempre um fork do repositório para a sua própria conta antes de efetuar alterações
* Não combine várias alterações num único pull request. Por exemplo, submeta as correções de erros e as atualizações da documentação em PRs separados
* Se o seu pull request apresentar conflitos de integração, certifique-se de que atualiza a sua cópia local de main para corresponder à versão existente no repositório principal antes de efetuar alterações
* Se estiver a submeter uma tradução, crie um único PR com todos os ficheiros traduzidos, uma vez que não aceitamos traduções parciais do conteúdo
* Se estiver a corrigir um erro tipográfico ou na documentação, pode combinar as alterações num único PR, quando apropriado

## Âmbito editorial e produtos de terceiros

Este currículo centra-se nas tecnologias da Microsoft e em normas abertas neutras em termos de fornecedor. As contribuições devem ter um objetivo educativo claro e não devem destinar-se principalmente a introduzir ou promover um produto comercial de terceiros, um serviço alojado, um encaminhador de modelos, um SDK, um servidor MCP ou qualquer outra oferta específica de um fornecedor.

O software de código aberto e as dependências de terceiros podem ser referenciados quando forem necessários para explicar uma norma aberta ou um cenário de interoperabilidade, forem apresentados de forma neutra e não se centrarem no produto ou ponto final alojado de um fornecedor. Se a contribuição proposta incluir um produto ou serviço específico de um fornecedor, abra uma issue e obtenha a aprovação dos responsáveis pela manutenção antes de submeter um pull request.

Os contribuidores devem divulgar qualquer relação profissional, participação na propriedade, patrocínio ou outra ligação relevante a um produto ou serviço referenciado na sua contribuição. Não inclua afirmações sem fundamento sobre preços, desempenho, segurança, privacidade ou comparações. Por predefinição, os exemplos executáveis não devem transmitir dados dos formandos nem realizar ações públicas através de um serviço externo de terceiros.

## Orientações gerais de redação

- Certifique-se de que todos os URLs estão entre parênteses retos, seguidos de um parêntese curvo, sem espaços extra à sua volta nem no seu interior `[]()`.
- Certifique-se de que qualquer ligação relativa (ou seja, ligações para outros ficheiros e pastas do repositório) começa por `./` que se refere a um ficheiro ou pasta localizado no diretório de trabalho atual ou `../` que se refere a um ficheiro ou pasta localizado num diretório de trabalho superior.
- Certifique-se de que qualquer ligação relativa (ou seja, ligações para outros ficheiros e pastas do repositório) tem um ID de rastreio (ou seja, `?` ou `&` depois `wt.mc_id=` ou `WT.mc_id=`) no final. As ligações para o `translations/` diretório gerado estão isentas de IDs de rastreio, mas têm de apontar para ficheiros existentes.
- Certifique-se de que qualquer URL dos seguintes domínios _github.com, microsoft.com, visualstudio.com, aka.ms e azure.com_ tem um ID de rastreio (ou seja, `?` ou `&` depois `wt.mc_id=` ou `WT.mc_id=`) no final.
- Certifique-se de que as suas ligações não incluem uma localização específica de um país (ou seja, `/en-us/` ou `/en/`).
- Certifique-se de que todas as imagens estão armazenadas na pasta `./images` indicada.
- Certifique-se de que os nomes das imagens são descritivos e utilizam caracteres ingleses, números e hífenes.

## Fluxos de trabalho do GitHub

Para obter informações sobre a configuração da exportação para PDF e a manutenção das dependências TypeScript, consulte
[Ferramentas do repositório](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Quando submeter um pull request, serão acionados quatro fluxos de trabalho diferentes para validar as regras anteriores.
Basta seguir as instruções aqui indicadas para passar nas verificações dos fluxos de trabalho.

- [Verificar ligações relativas inválidas](#check-broken-relative-paths)
- [Verificar se os caminhos têm rastreio](#check-paths-have-tracking)
- [Verificar se os URLs têm rastreio](#check-urls-have-tracking)
- [Verificar se os URLs não têm localização](#check-urls-dont-have-locale)

### Verificar ligações relativas inválidas

Este fluxo de trabalho garante que todos os caminhos relativos dos seus ficheiros funcionam.
Este repositório está publicado no GitHub Pages, por isso tem de ter muito cuidado ao escrever as ligações que permitem navegar entre as páginas, para não encaminhar ninguém para o local errado.

Para se certificar de que as ligações funcionam corretamente, basta verificá-las no VS Code.

Por exemplo, ao passar o cursor sobre uma ligação nos seus ficheiros, será apresentada uma opção para a abrir premindo **Ctrl + clique**

![Captura de ecrã do VS Code a abrir ligações](../../translated_images/pt-PT/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Se clicar numa ligação e esta não funcionar localmente, o fluxo de trabalho será certamente acionado e a ligação também não funcionará no GitHub.

Para corrigir este problema, tente escrever a ligação com a ajuda do VS Code.

Ao escrever `./` ou `../` o VS Code apresenta opções disponíveis para selecionar, de acordo com o que escreveu.

![Captura de ecrã do VS Code a selecionar um caminho relativo](../../translated_images/pt-PT/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Siga o caminho clicando no ficheiro ou na pasta pretendida e terá a certeza de que o caminho não está inválido.

Depois de adicionar o caminho relativo correto, guardar e enviar as alterações, o fluxo de trabalho será novamente acionado para as verificar.
Se passar na verificação, está tudo pronto.

### Verificar se os caminhos têm rastreio

Este fluxo de trabalho garante que os caminhos relativos têm IDs de rastreio, exceto as ligações para o `translations/` diretório gerado. A verificação de caminhos inválidos continua a validar esses destinos de tradução.
Este repositório está publicado no GitHub Pages, por isso temos de acompanhar a navegação entre os diferentes ficheiros e pastas.

Para se certificar de que os caminhos relativos incluem o rastreio, verifique se o texto seguinte aparece `?wt.mc_id=` no final do caminho.
Se estiver anexado aos caminhos relativos, passará nesta verificação.

Caso contrário, poderá receber o seguinte erro.

![Captura de ecrã de um comentário do GitHub a indicar a falta de rastreio nos caminhos](../../translated_images/pt-PT/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Para corrigir este problema, tente abrir o caminho do ficheiro assinalado pelo fluxo de trabalho e adicionar o ID de rastreio no final dos caminhos relativos.

Depois de adicionar o ID de rastreio, guardar e enviar as alterações, o fluxo de trabalho será novamente acionado para as verificar.
Se passar na verificação, está tudo pronto.

### Verificar se os URLs têm rastreio

Este fluxo de trabalho garante que todos os URLs da Web incluem rastreio.
Este repositório está disponível para todos, por isso tem de se certificar de que o acesso é rastreado, para saber de onde vem o tráfego.

Para se certificar de que os URLs incluem rastreio, verifique se o texto seguinte aparece `?wt.mc_id=` no final do URL.
Se estiver anexado aos URLs, passará nesta verificação.

Caso contrário, poderá receber o seguinte erro.

![Captura de ecrã de um comentário do GitHub a indicar a falta de rastreio nos URLs](../../translated_images/pt-PT/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Para corrigir este problema, tente abrir o caminho do ficheiro assinalado pelo fluxo de trabalho e adicionar o ID de rastreio no final dos URLs.

Depois de adicionar o ID de rastreio, guardar e enviar as alterações, o fluxo de trabalho será novamente acionado para as verificar.
Se passar na verificação, está tudo pronto.

### Verificar se os URLs não têm localização

Este fluxo de trabalho garante que os URLs da Web não incluem uma localização específica de um país.
Este repositório está disponível em todo o mundo, por isso tem de se certificar de que não inclui a localização do seu país nos URLs.

Para se certificar de que os URLs não incluem uma localização de país, verifique se o texto seguinte aparece `/en-us/` ou `/en/` ou qualquer outra localização de idioma em qualquer parte do URL.
Se não estiver presente nos URLs, passará nesta verificação.

Caso contrário, poderá receber o seguinte erro.

![Captura de ecrã de um comentário do GitHub a indicar a inclusão da localização de um país nos URLs](../../translated_images/pt-PT/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Para corrigir este problema, tente abrir o caminho do ficheiro assinalado pelo fluxo de trabalho e remover a localização do país dos URLs.

Depois de remover a localização do país, guardar e enviar as alterações, o fluxo de trabalho será novamente acionado para as verificar.
Se passar na verificação, está tudo pronto.

Parabéns! Entraremos em contacto consigo assim que possível, com comentários sobre a sua contribuição.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->