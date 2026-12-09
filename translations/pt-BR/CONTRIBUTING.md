# Contribuindo

Este projeto aceita contribuições e sugestões. A maioria das contribuições exige que você
concorde com um Contrato de Licença de Colaborador (CLA), declarando que você tem o direito de
conceder, e de fato concede, a nós os direitos de usar sua contribuição. Para saber mais, acesse
<https://cla.microsoft.com>.

> Importante: ao traduzir textos neste repositório, certifique-se de não usar tradução automática. Verificaremos as traduções por meio da comunidade, portanto, candidate-se para traduzir apenas nos idiomas em que você tem proficiência.

Quando você envia uma solicitação de pull request, um CLA-bot determinará automaticamente se você precisa
fornecer um CLA e identificará a PR adequadamente (por exemplo, com um rótulo ou comentário). Basta seguir as
instruções fornecidas pelo bot. Você só precisará fazer isso uma vez em todos os repositórios que usam nosso CLA.

## Código de Conduta

Este projeto adotou o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Para saber mais, leia as [Perguntas frequentes sobre o Código de Conduta](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ou entre em contato com [opencode@microsoft.com](mailto:opencode@microsoft.com) se tiver outras dúvidas ou comentários.

## Dúvida ou problema?

Não abra issues do GitHub para dúvidas gerais de suporte, pois a lista do GitHub deve ser usada para solicitações de recursos e relatórios de bugs. Assim, podemos acompanhar com mais facilidade os problemas ou bugs reais no código e manter a discussão geral separada do código propriamente dito.

## Erros de digitação, problemas, bugs e contribuições

Sempre que enviar alterações ao repositório Generative AI for Beginners, siga estas recomendações.

* Sempre crie um fork do repositório na sua própria conta antes de fazer modificações
* Não combine várias alterações em uma única solicitação de pull request. Por exemplo, envie correções de bugs e atualizações da documentação em PRs separados
* Se sua solicitação de pull request mostrar conflitos de mesclagem, atualize sua cópia local de main para espelhar o conteúdo de main no repositório principal antes de fazer modificações
* Se você estiver enviando uma tradução, crie uma única PR para todos os arquivos traduzidos, pois não aceitamos traduções parciais do conteúdo
* Se você estiver enviando uma correção de erro de digitação ou da documentação, poderá combinar as modificações em uma única PR, quando apropriado

## Escopo editorial e produtos de terceiros

Este currículo tem como foco as tecnologias da Microsoft e os padrões abertos neutros em relação a fornecedores. As contribuições devem atender a um propósito educacional claro e não devem ter como objetivo principal apresentar ou promover um produto comercial de terceiros, serviço hospedado, roteador de modelos, SDK, servidor MCP ou outra oferta específica de um fornecedor.

Softwares de código aberto e dependências de terceiros podem ser mencionados quando forem necessários para explicar um padrão aberto ou um cenário de interoperabilidade, forem apresentados de maneira neutra e não tiverem como foco um produto ou endpoint hospedado de um fornecedor. Se a contribuição proposta incluir um produto ou serviço específico de um fornecedor, abra uma issue e obtenha a aprovação dos mantenedores antes de enviar uma solicitação de pull request.

Os colaboradores devem declarar qualquer vínculo profissional, participação societária, patrocínio ou outra afiliação relevante com um produto ou serviço mencionado em sua contribuição. Não inclua alegações sem comprovação sobre preços, desempenho, segurança, privacidade ou comparações. Por padrão, exemplos executáveis não devem transmitir dados de alunos nem realizar ações públicas por meio de um serviço externo de terceiros.

## Orientações gerais de escrita

- Certifique-se de que todos os URLs estejam entre colchetes seguidos de parênteses, sem espaços extras ao redor ou dentro deles `[]()`.
- Certifique-se de que todos os links relativos (ou seja, links para outros arquivos e pastas no repositório) comecem com `./`, que se refere a um arquivo ou pasta localizado no diretório de trabalho atual, ou com `../`, que se refere a um arquivo ou pasta localizado em um diretório de trabalho pai.
- Certifique-se de que todos os links relativos (ou seja, links para outros arquivos e pastas no repositório) tenham um ID de rastreamento (ou seja, `?` ou `&` seguido de `wt.mc_id=` ou `WT.mc_id=`) no final.
- Certifique-se de que todos os URLs dos seguintes domínios _github.com, microsoft.com, visualstudio.com, aka.ms e azure.com_ tenham um ID de rastreamento (ou seja, `?` ou `&` seguido de `wt.mc_id=` ou `WT.mc_id=`) no final.
- Certifique-se de que seus links não incluam uma localidade específica de um país (ou seja, `/en-us/` ou `/en/`).
- Certifique-se de que todas as imagens estejam armazenadas na pasta `./images`.
- Certifique-se de que as imagens tenham nomes descritivos compostos por caracteres ingleses, números e hífens.

## Fluxos de trabalho do GitHub

Para configurar a exportação para PDF e manter as dependências do TypeScript, consulte
[Ferramentas do repositório](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Quando você envia uma solicitação de pull request, quatro fluxos de trabalho diferentes são acionados para validar as regras anteriores.
Basta seguir as instruções listadas aqui para que as verificações dos fluxos de trabalho sejam aprovadas.

- [Verificar caminhos relativos inválidos](#check-broken-relative-paths)
- [Verificar se os caminhos têm rastreamento](#check-paths-have-tracking)
- [Verificar se os URLs têm rastreamento](#check-urls-have-tracking)
- [Verificar se os URLs não têm localidade](#check-urls-dont-have-locale)

### Verificar caminhos relativos inválidos

Este fluxo de trabalho verifica se todos os caminhos relativos nos seus arquivos estão funcionando.
Este repositório é publicado no GitHub Pages, então é preciso ter muito cuidado ao digitar os links que conectam tudo, para não direcionar ninguém ao lugar errado.

Para garantir que seus links estejam funcionando corretamente, basta usar o VS Code para verificá-los.

Por exemplo, ao passar o cursor sobre qualquer link nos seus arquivos, você verá uma solicitação para segui-lo pressionando **ctrl + clique**

![Captura de tela do recurso de seguir links do VS Code](../../translated_images/pt-BR/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Captura de tela da solicitação do VS Code para seguir um link ao passar o cursor sobre ele.")

Se você clicar em um link e ele não funcionar localmente, certamente o fluxo de trabalho será acionado e ele também não funcionará no GitHub.

Para corrigir esse problema, tente digitar o link com a ajuda do VS Code.

Ao digitar `./` ou `../`, o VS Code solicitará que você escolha uma das opções disponíveis, de acordo com o que digitou.

![Captura de tela da seleção de caminho relativo no VS Code](../../translated_images/pt-BR/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Captura de tela da solicitação do VS Code para selecionar um caminho relativo em uma lista pop-up.")

Siga o caminho clicando no arquivo ou na pasta desejada e você terá certeza de que seu caminho não está inválido.

Depois de adicionar o caminho relativo correto, salve e envie suas alterações para que o fluxo de trabalho seja acionado novamente e verifique as alterações.
Se você passar na verificação, está tudo certo.

### Verificar se os caminhos têm rastreamento

Este fluxo de trabalho verifica se todos os caminhos relativos têm rastreamento.
Este repositório é publicado no GitHub Pages, então precisamos acompanhar a navegação entre os diferentes arquivos e pastas.

Para garantir que seus caminhos relativos tenham rastreamento, basta verificar se o seguinte texto `?wt.mc_id=` aparece no final do caminho.
Se ele estiver anexado aos seus caminhos relativos, você passará nesta verificação.

Caso contrário, você poderá receber o seguinte erro.

![Captura de tela de comentário do GitHub sobre caminhos sem rastreamento](../../translated_images/pt-BR/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Captura de tela de um comentário do GitHub que mostra a falta de rastreamento nos caminhos relativos")

Para corrigir esse problema, tente abrir o caminho do arquivo destacado pelo fluxo de trabalho e adicionar o ID de rastreamento ao final dos caminhos relativos.

Depois de adicionar o ID de rastreamento, salve e envie suas alterações para que o fluxo de trabalho seja acionado novamente e verifique as alterações.
Se você passar na verificação, está tudo certo.

### Verificar se os URLs têm rastreamento

Este fluxo de trabalho verifica se todos os URLs da Web têm rastreamento.
Este repositório está disponível para todos, então é preciso acompanhar os acessos para saber de onde vem o tráfego.

Para garantir que seus URLs tenham rastreamento, basta verificar se o seguinte texto `?wt.mc_id=` aparece no final do URL.
Se ele estiver anexado aos seus URLs, você passará nesta verificação.

Caso contrário, você poderá receber o seguinte erro.

![Captura de tela de comentário do GitHub sobre URLs sem rastreamento](../../translated_images/pt-BR/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Captura de tela de um comentário do GitHub que mostra a falta de rastreamento nos URLs")

Para corrigir esse problema, tente abrir o caminho do arquivo destacado pelo fluxo de trabalho e adicionar o ID de rastreamento ao final dos URLs.

Depois de adicionar o ID de rastreamento, salve e envie suas alterações para que o fluxo de trabalho seja acionado novamente e verifique as alterações.
Se você passar na verificação, está tudo certo.

### Verificar se os URLs não têm localidade

Este fluxo de trabalho verifica se os URLs da Web não incluem uma localidade específica de um país.
Este repositório está disponível para pessoas do mundo todo, então é preciso garantir que os URLs não incluam a localidade do seu país.

Para garantir que seus URLs não incluam uma localidade de país, basta verificar se o seguinte texto `/en-us/` ou `/en/`, ou qualquer outra localidade de idioma, aparece em algum lugar do URL.
Se ele não estiver presente nos seus URLs, você passará nesta verificação.

Caso contrário, você poderá receber o seguinte erro.

![Captura de tela de comentário do GitHub sobre localidade de país](../../translated_images/pt-BR/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Captura de tela de um comentário do GitHub que mostra a inclusão de uma localidade de país nos URLs")

Para corrigir esse problema, tente abrir o caminho do arquivo destacado pelo fluxo de trabalho e remover a localidade de país dos URLs.

Depois de remover a localidade de país, salve e envie suas alterações para que o fluxo de trabalho seja acionado novamente e verifique as alterações.
Se você passar na verificação, está tudo certo.

Parabéns! Entraremos em contato com você o mais rápido possível com comentários sobre sua contribuição.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->