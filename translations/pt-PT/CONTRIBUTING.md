# Contribuir

Este projeto acolhe contribuições e sugestões. A maioria das contribuições exige que
concorde com um Acordo de Licença de Contribuidor (CLA), declarando que tem o direito de
nos conceder, e que efetivamente nos concede, os direitos de utilização da sua contribuição. Para mais informações, visite
<https://cla.microsoft.com>.

> Importante: ao traduzir texto neste repositório, certifique-se de que não utiliza tradução automática. Verificaremos as traduções através da comunidade, por isso, voluntarie-se apenas para traduções em idiomas que domine.

Quando submeter um pedido de pull, um CLA-bot determinará automaticamente se precisa
de fornecer um CLA e identificará o PR em conformidade (por exemplo, com uma etiqueta ou um comentário). Basta seguir as
instruções fornecidas pelo bot. Só terá de o fazer uma vez em todos os repositórios que utilizem o nosso CLA.

## Código de Conduta

Este projeto adotou o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Para mais informações, leia as [Perguntas frequentes sobre o Código de Conduta](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ou contacte [opencode@microsoft.com](mailto:opencode@microsoft.com) se tiver outras dúvidas ou comentários.

## Dúvidas ou problemas?

Não abra problemas no GitHub para questões gerais de suporte, uma vez que a lista do GitHub deve ser utilizada para pedidos de funcionalidades e relatórios de erros. Assim, podemos acompanhar mais facilmente os problemas ou erros efetivos no código e manter a discussão geral separada do código propriamente dito.

## Erros tipográficos, problemas, erros e contribuições

Sempre que submeter alterações ao repositório Generative AI for Beginners, siga estas recomendações.

* Faça sempre uma bifurcação do repositório para a sua própria conta antes de fazer alterações
* Não combine várias alterações num único pedido de pull. Por exemplo, submeta separadamente qualquer correção de erros e atualização da documentação através de PRs distintos
* Se o seu pedido de pull apresentar conflitos de intercalação, certifique-se de que atualiza a sua cópia local de main para corresponder à do repositório principal antes de fazer alterações
* Se estiver a submeter uma tradução, crie um PR para todos os ficheiros traduzidos, uma vez que não aceitamos traduções parciais do conteúdo
* Se estiver a submeter uma correção de erros tipográficos ou da documentação, pode combinar as alterações num único PR, quando adequado

## Âmbito editorial e produtos de terceiros

Este currículo centra-se nas tecnologias da Microsoft e em normas abertas independentes de fornecedores. As contribuições devem ter um objetivo educativo claro e não devem ter como principal finalidade introduzir ou promover um produto comercial de terceiros, um serviço alojado, um encaminhador de modelos, um SDK, um servidor MCP ou outra oferta específica de um fornecedor.

O software de código aberto e as dependências de terceiros podem ser mencionados quando forem necessários para explicar uma norma aberta ou um cenário de interoperabilidade, forem apresentados de forma neutra e não se centrarem num produto ou ponto de acesso alojado de um fornecedor. Se a contribuição que propõe incluir um produto ou serviço específico de um fornecedor, abra um problema e obtenha a aprovação dos responsáveis pela manutenção antes de submeter um pedido de pull.

Os contribuidores devem declarar qualquer emprego, propriedade, patrocínio ou outra afiliação relevante com um produto ou serviço mencionado na sua contribuição. Não inclua alegações não fundamentadas sobre preços, desempenho, segurança, privacidade ou comparações. Por predefinição, os exemplos executáveis não devem transmitir dados dos alunos nem realizar ações públicas através de um serviço externo de terceiros.

## Orientações gerais de redação

- Certifique-se de que todos os URLs estão entre parênteses retos, seguidos de parênteses, sem espaços adicionais à volta nem dentro deles `[]()`.
- Certifique-se de que qualquer ligação relativa (ou seja, ligações para outros ficheiros e pastas do repositório) começa com um `./` que se refira a um ficheiro ou pasta localizado no diretório de trabalho atual, ou com um `../` que se refira a um ficheiro ou pasta localizado num diretório de trabalho superior.
- Certifique-se de que qualquer ligação relativa (ou seja, ligações para outros ficheiros e pastas do repositório) tem um ID de acompanhamento (ou seja, `?` ou `&`, seguido de `wt.mc_id=` ou `WT.mc_id=`) no final.
- Certifique-se de que qualquer URL dos seguintes domínios _github.com, microsoft.com, visualstudio.com, aka.ms e azure.com_ tem um ID de acompanhamento (ou seja, `?` ou `&`, seguido de `wt.mc_id=` ou `WT.mc_id=`) no final.
- Certifique-se de que as suas ligações não incluem uma região específica de um país (ou seja, `/en-us/` ou `/en/`).
- Certifique-se de que todas as imagens estão guardadas na pasta `./images`.
- Certifique-se de que as imagens têm nomes descritivos, usando caracteres ingleses, números e hífenes no nome do ficheiro.

## Fluxos de trabalho do GitHub

Para obter informações sobre a configuração da exportação para PDF e a manutenção das dependências TypeScript, consulte
[Ferramentas do repositório](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Quando submeter um pedido de pull, serão acionados quatro fluxos de trabalho diferentes para validar as regras anteriores.
Basta seguir as instruções indicadas aqui para passar nas verificações dos fluxos de trabalho.

- [Verificar caminhos relativos inválidos](#check-broken-relative-paths)
- [Verificar se os caminhos têm acompanhamento](#check-paths-have-tracking)
- [Verificar se os URLs têm acompanhamento](#check-urls-have-tracking)
- [Verificar se os URLs não têm uma região](#check-urls-dont-have-locale)

### Verificar caminhos relativos inválidos

Este fluxo de trabalho garante que todos os caminhos relativos dos seus ficheiros funcionam.
Este repositório está implementado no GitHub Pages, por isso tem de ter muito cuidado ao escrever as ligações que juntam tudo, para não direcionar ninguém para o local errado.

Para se certificar de que as suas ligações funcionam corretamente, basta verificá-las no VS Code.

Por exemplo, ao passar o cursor sobre qualquer ligação nos seus ficheiros, será convidado a segui-la premindo **ctrl + clique**

![Captura de ecrã do VS Code a seguir ligações](../../translated_images/pt-PT/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Captura de ecrã do aviso do VS Code para seguir uma ligação ao passar o cursor sobre ela.")

Se clicar numa ligação e esta não funcionar localmente, o fluxo de trabalho será certamente acionado e a ligação também não funcionará no GitHub.

Para resolver este problema, tente escrever a ligação com a ajuda do VS Code.

Quando escreve `./` ou `../`, o VS Code apresenta opções disponíveis para escolher, de acordo com o que escreveu.

![Captura de ecrã do VS Code a selecionar um caminho relativo](../../translated_images/pt-PT/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Captura de ecrã do aviso do VS Code para selecionar um caminho relativo numa lista pop-up.")

Siga o caminho clicando no ficheiro ou na pasta pretendidos para ter a certeza de que o caminho não está inválido.

Depois de adicionar o caminho relativo correto, guardar e enviar as alterações, o fluxo de trabalho será novamente acionado para as verificar.
Se passar na verificação, está tudo pronto.

### Verificar se os caminhos têm acompanhamento

Este fluxo de trabalho garante que todos os caminhos relativos incluem acompanhamento.
Este repositório está implementado no GitHub Pages, por isso precisamos de acompanhar a navegação entre os diferentes ficheiros e pastas.

Para se certificar de que os seus caminhos relativos incluem acompanhamento, basta verificar se o seguinte texto `?wt.mc_id=` está no final do caminho.
Se for acrescentado aos seus caminhos relativos, passará nesta verificação.

Caso contrário, poderá receber o seguinte erro.

![Captura de ecrã de comentário do GitHub sobre acompanhamento em falta nos caminhos](../../translated_images/pt-PT/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Captura de ecrã de um comentário do GitHub que indica a falta de acompanhamento nos caminhos relativos")

Para resolver este problema, tente abrir o caminho do ficheiro assinalado pelo fluxo de trabalho e adicionar o ID de acompanhamento ao final dos caminhos relativos.

Depois de adicionar o ID de acompanhamento, guardar e enviar as alterações, o fluxo de trabalho será novamente acionado para as verificar.
Se passar na verificação, está tudo pronto.

### Verificar se os URLs têm acompanhamento

Este fluxo de trabalho garante que todos os URLs da Web incluem acompanhamento.
Este repositório está disponível para todos, por isso tem de se certificar de que acompanha os acessos para saber de onde vem o tráfego.

Para se certificar de que os seus URLs incluem acompanhamento, basta verificar se o seguinte texto `?wt.mc_id=` está no final do URL.
Se for acrescentado aos seus URLs, passará nesta verificação.

Caso contrário, poderá receber o seguinte erro.

![Captura de ecrã de comentário do GitHub sobre acompanhamento em falta nos URLs](../../translated_images/pt-PT/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Captura de ecrã de um comentário do GitHub que indica a falta de acompanhamento nos URLs")

Para resolver este problema, tente abrir o caminho do ficheiro assinalado pelo fluxo de trabalho e adicionar o ID de acompanhamento ao final dos URLs.

Depois de adicionar o ID de acompanhamento, guardar e enviar as alterações, o fluxo de trabalho será novamente acionado para as verificar.
Se passar na verificação, está tudo pronto.

### Verificar se os URLs não têm uma região

Este fluxo de trabalho garante que nenhum URL da Web inclui uma região específica de um país.
Este repositório está disponível para todos, em todo o mundo, por isso tem de se certificar de que não inclui a região do seu país nos URLs.

Para se certificar de que os seus URLs não incluem uma região de um país, basta verificar se o seguinte texto `/en-us/` ou `/en/`, ou qualquer outra região linguística, aparece em qualquer parte do URL.
Se não estiver presente nos seus URLs, passará nesta verificação.

Caso contrário, poderá receber o seguinte erro.

![Captura de ecrã de comentário do GitHub sobre uma região de país](../../translated_images/pt-PT/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Captura de ecrã de um comentário do GitHub que indica a inclusão de uma região de país nos URLs")

Para resolver este problema, tente abrir o caminho do ficheiro assinalado pelo fluxo de trabalho e remover a região do país dos URLs.

Depois de remover a região do país, guardar e enviar as alterações, o fluxo de trabalho será novamente acionado para as verificar.
Se passar na verificação, está tudo pronto.

Parabéns! Entraremos em contacto consigo assim que possível com comentários sobre a sua contribuição.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->