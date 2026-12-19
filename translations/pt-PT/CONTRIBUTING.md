# Contribuir

Este projeto aceita contribuições e sugestões. A maioria das contribuições exige que
aceite um Contrato de Licença de Contribuidor (CLA) declarando que tem o direito de
e que efetivamente concede, os direitos de utilização da sua contribuição. Para mais informações, visite
<https://cla.microsoft.com>.

> Importante: ao traduzir texto neste repositório, certifique-se de que não utiliza tradução automática. As traduções serão verificadas pela comunidade, por isso, só se voluntarie para traduzir para idiomas que domine.

Quando submete um pedido de alteração, um bot da CLA determina automaticamente se precisa
de fornecer uma CLA e assinala o PR em conformidade (por exemplo, com uma etiqueta ou um comentário). Basta seguir as
instruções fornecidas pelo bot. Só terá de o fazer uma vez em todos os repositórios que utilizem a nossa CLA.

## Código de Conduta

Este projeto adotou o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Para mais informações, leia as [Perguntas frequentes sobre o Código de Conduta](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ou contacte [opencode@microsoft.com](mailto:opencode@microsoft.com) se tiver outras dúvidas ou comentários.

## Dúvidas ou problemas?

Não abra issues do GitHub para questões gerais de suporte, uma vez que a lista do GitHub se destina a pedidos de funcionalidades e relatórios de erros. Assim, podemos acompanhar mais facilmente os problemas ou erros reais no código e manter a discussão geral separada do código propriamente dito.

## Erros tipográficos, problemas, erros e contribuições

Sempre que submeter alterações ao repositório Generative AI for Beginners, siga estas recomendações.

* Crie sempre um fork do repositório na sua própria conta antes de fazer alterações
* Não junte várias alterações num único pedido de alteração. Por exemplo, submeta as correções de erros e as atualizações da documentação em PRs separados
* Se o seu pedido de alteração apresentar conflitos de intercalação, certifique-se de que atualiza a sua cópia local de main para corresponder à do repositório principal antes de fazer alterações
* Se estiver a submeter uma tradução, crie um único PR com todos os ficheiros traduzidos, uma vez que não aceitamos traduções parciais do conteúdo
* Se estiver a corrigir um erro tipográfico ou na documentação, pode juntar várias alterações num único PR, quando for adequado

## Âmbito editorial e produtos de terceiros

Este currículo centra-se nas tecnologias da Microsoft e em normas abertas independentes de fornecedores. As contribuições devem ter um objetivo educativo claro e não devem destinar-se principalmente a introduzir ou promover um produto comercial de terceiros, um serviço alojado, um encaminhador de modelos, um SDK, um servidor MCP ou outra oferta específica de um fornecedor.

O software de código aberto e as dependências de terceiros podem ser mencionados quando forem necessários para explicar uma norma aberta ou um cenário de interoperabilidade, forem apresentados de forma imparcial e não se centrarem num produto ou ponto final alojado de um fornecedor. Se a contribuição proposta incluir um produto ou serviço específico de um fornecedor, abra uma issue e obtenha a aprovação dos responsáveis pela manutenção antes de submeter um pedido de alteração.

Os contribuidores devem divulgar qualquer relação profissional, participação, patrocínio ou outra afiliação relevante com um produto ou serviço mencionado na sua contribuição. Não inclua afirmações não fundamentadas sobre preços, desempenho, segurança, privacidade ou comparações. Por predefinição, os exemplos executáveis não devem transmitir dados dos alunos nem realizar ações públicas através de um serviço externo de terceiros.

## Orientações gerais de redação

- Certifique-se de que todos os URLs estão entre parênteses retos, seguidos de parênteses curvos, sem espaços adicionais à sua volta ou no seu interior `[]()`.
- Certifique-se de que todas as ligações relativas (isto é, ligações para outros ficheiros e pastas do repositório) começam por `./` que indica um ficheiro ou uma pasta localizado no diretório de trabalho atual, ou por `../` que indica um ficheiro ou uma pasta localizado num diretório de trabalho principal.
- Certifique-se de que todas as ligações relativas (isto é, ligações para outros ficheiros e pastas do repositório) têm um ID de acompanhamento (isto é, `?` ou `&` depois `wt.mc_id=` ou `WT.mc_id=`) no final. As ligações para o diretório `translations/` gerado estão dispensadas de IDs de acompanhamento, mas têm de apontar para ficheiros existentes.
- Certifique-se de que todos os URLs dos seguintes domínios _github.com, microsoft.com, visualstudio.com, aka.ms e azure.com_ têm um ID de acompanhamento (isto é, `?` ou `&` depois `wt.mc_id=` ou `WT.mc_id=`) no final.
- Certifique-se de que as suas ligações não incluem uma localização regional específica de um país (isto é, `/en-us/` ou `/en/`).
- Certifique-se de que todas as imagens estão armazenadas na pasta `./images` .
- Certifique-se de que os nomes das imagens são descritivos e utilizam caracteres ingleses, números e hífenes.

## Fluxos de trabalho do GitHub

Para obter informações sobre a configuração da exportação para PDF e a manutenção das dependências de TypeScript, consulte
[Ferramentas do repositório](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Quando submete um pedido de alteração, são iniciados quatro fluxos de trabalho diferentes para validar as regras anteriores.
Basta seguir as instruções indicadas aqui para passar nas verificações dos fluxos de trabalho.

- [Verificar ligações relativas inválidas](#check-broken-relative-paths)
- [Verificar se os caminhos têm acompanhamento](#check-paths-have-tracking)
- [Verificar se os URLs têm acompanhamento](#check-urls-have-tracking)
- [Verificar se os URLs não têm localização regional](#check-urls-dont-have-locale)

### Verificar ligações relativas inválidas

Este fluxo de trabalho garante que todos os caminhos relativos nos seus ficheiros funcionam.
Este repositório está implementado no GitHub Pages, por isso, tenha muito cuidado ao escrever as ligações que interligam tudo, para não encaminhar ninguém para o local errado.

Para se certificar de que as ligações funcionam corretamente, basta usar o VS Code para as verificar.

Por exemplo, quando passa o rato sobre uma ligação nos seus ficheiros, é-lhe pedido que a abra premindo **Ctrl + clique**

![Captura de ecrã do VS Code a abrir ligações](../../translated_images/pt-PT/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Se clicar numa ligação e esta não funcionar localmente, o fluxo de trabalho será certamente acionado e a ligação também não funcionará no GitHub.

Para resolver este problema, experimente escrever a ligação com a ajuda do VS Code.

Quando escrever `./` ou `../` o VS Code irá sugerir opções disponíveis de acordo com o que escreveu.

![Captura de ecrã do VS Code a selecionar um caminho relativo](../../translated_images/pt-PT/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Siga o caminho clicando no ficheiro ou na pasta pretendidos e terá a certeza de que o caminho não está inválido.

Depois de adicionar o caminho relativo correto, guardar e enviar as alterações, o fluxo de trabalho será novamente iniciado para as verificar.
Se passar na verificação, está tudo pronto.

### Verificar se os caminhos têm acompanhamento

Este fluxo de trabalho garante que os caminhos relativos têm IDs de acompanhamento, exceto as ligações para o diretório `translations/` . A verificação de caminhos inválidos continua a validar esses destinos de tradução.
Este repositório está implementado no GitHub Pages, por isso, temos de acompanhar a navegação entre os vários ficheiros e pastas.

Para se certificar de que os seus caminhos relativos incluem acompanhamento, basta verificar se contêm o seguinte texto `?wt.mc_id=` no final do caminho.
Se este texto estiver acrescentado aos seus caminhos relativos, passará nesta verificação.

Caso contrário, poderá receber o seguinte erro.

![Captura de ecrã de um comentário do GitHub que indica que falta acompanhamento nos caminhos](../../translated_images/pt-PT/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Para resolver este problema, tente abrir o caminho do ficheiro assinalado pelo fluxo de trabalho e adicionar o ID de acompanhamento no final dos caminhos relativos.

Depois de adicionar o ID de acompanhamento, guardar e enviar as alterações, o fluxo de trabalho será novamente iniciado para as verificar.
Se passar na verificação, está tudo pronto.

### Verificar se os URLs têm acompanhamento

Este fluxo de trabalho garante que todos os URLs da Web incluem acompanhamento.
Este repositório está disponível para todos, por isso, tem de garantir que o acesso é acompanhado para saber de onde vem o tráfego.

Para se certificar de que os seus URLs incluem acompanhamento, basta verificar se contêm o seguinte texto `?wt.mc_id=` no final do URL.
Se este texto estiver acrescentado aos seus URLs, passará nesta verificação.

Caso contrário, poderá receber o seguinte erro.

![Captura de ecrã de um comentário do GitHub que indica que falta acompanhamento nos URLs](../../translated_images/pt-PT/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Para resolver este problema, tente abrir o caminho do ficheiro assinalado pelo fluxo de trabalho e adicionar o ID de acompanhamento no final dos URLs.

Depois de adicionar o ID de acompanhamento, guardar e enviar as alterações, o fluxo de trabalho será novamente iniciado para as verificar.
Se passar na verificação, está tudo pronto.

### Verificar se os URLs não têm localização regional

Este fluxo de trabalho garante que os URLs da Web não incluem uma localização regional específica de um país.
Este repositório está disponível para pessoas de todo o mundo, por isso, certifique-se de que não inclui a localização regional do seu país nos URLs.

Para se certificar de que os seus URLs não incluem a localização regional de um país, basta verificar se contêm o seguinte texto `/en-us/` ou `/en/` ou qualquer outra localização regional de idioma em qualquer parte do URL.
Se este texto não estiver presente nos seus URLs, passará nesta verificação.

Caso contrário, poderá receber o seguinte erro.

![Captura de ecrã de um comentário do GitHub sobre a localização regional de um país](../../translated_images/pt-PT/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Para resolver este problema, tente abrir o caminho do ficheiro assinalado pelo fluxo de trabalho e remover dos URLs a localização regional do país.

Depois de remover a localização regional do país, guardar e enviar as alterações, o fluxo de trabalho será novamente iniciado para as verificar.
Se passar na verificação, está tudo pronto.

Parabéns! Entraremos em contacto consigo assim que possível para lhe dar feedback sobre a sua contribuição.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->