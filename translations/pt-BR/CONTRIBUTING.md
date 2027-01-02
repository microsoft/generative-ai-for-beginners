# Contribuição

Este projeto aceita contribuições e sugestões. A maioria das contribuições exige que você
aceite um Contrato de Licença de Contribuidor (CLA) declarando que você tem o direito de conceder, e de fato concede,
a nós os direitos de usar sua contribuição. Para obter detalhes, acesse
<https://cla.microsoft.com>.

> Importante: ao traduzir textos neste repositório, não use tradução automática. As traduções serão verificadas pela comunidade; portanto, ofereça-se para traduzir apenas para idiomas nos quais você seja fluente.

Ao enviar uma solicitação pull, um bot da CLA determinará automaticamente se você precisa
fornecer uma CLA e identificará a solicitação pull adequadamente (por exemplo, com um rótulo ou comentário). Basta seguir as
instruções fornecidas pelo bot. Você só precisará fazer isso uma vez em todos os repositórios que usam nossa CLA.

## Código de Conduta

Este projeto adotou o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Para saber mais, leia as [Perguntas frequentes sobre o Código de Conduta](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ou entre em contato pelo endereço [opencode@microsoft.com](mailto:opencode@microsoft.com) se tiver outras dúvidas ou comentários.

## Dúvida ou problema?

Não abra issues no GitHub para perguntas gerais de suporte, pois a lista do GitHub deve ser usada para solicitações de recursos e relatórios de bugs. Assim, podemos acompanhar com mais facilidade problemas reais ou bugs no código e manter as discussões gerais separadas do código em si.

## Erros de digitação, problemas, bugs e contribuições

Ao enviar qualquer alteração para o repositório Generative AI for Beginners, siga estas recomendações.

* Sempre faça um fork do repositório para sua própria conta antes de fazer alterações
* Não combine várias alterações em uma única solicitação pull. Por exemplo, envie correções de bugs e atualizações da documentação em solicitações pull separadas
* Se sua solicitação pull apresentar conflitos de mesclagem, atualize sua cópia local de main para que ela corresponda ao conteúdo de main no repositório principal antes de fazer alterações
* Se você estiver enviando uma tradução, crie uma solicitação pull para todos os arquivos traduzidos, pois não aceitamos traduções parciais do conteúdo
* Se você estiver enviando uma correção de erro de digitação ou da documentação, poderá combinar as alterações em uma única solicitação pull, quando apropriado

## Escopo editorial e produtos de terceiros

Este currículo se concentra nas tecnologias da Microsoft e em padrões abertos neutros em relação a fornecedores. As contribuições devem ter uma finalidade educacional clara e não devem ter como objetivo principal apresentar ou promover um produto comercial de terceiros, serviço hospedado, roteador de modelos, SDK, servidor MCP ou outra oferta específica de um fornecedor.

Softwares de código aberto e dependências de terceiros podem ser mencionados quando forem necessários para explicar um padrão aberto ou um cenário de interoperabilidade, forem apresentados de forma neutra e não tiverem como foco o produto ou endpoint hospedado de um fornecedor. Se a contribuição proposta incluir um produto ou serviço específico de um fornecedor, abra uma issue e obtenha a aprovação dos mantenedores antes de enviar uma solicitação pull.

Os colaboradores devem declarar qualquer vínculo relevante de emprego, propriedade, patrocínio ou outra afiliação com um produto ou serviço mencionado na contribuição. Não inclua afirmações sem respaldo sobre preços, desempenho, segurança, privacidade ou comparações. Por padrão, exemplos executáveis não devem transmitir dados dos alunos nem realizar ações públicas por meio de um serviço externo de terceiros.

## Orientações gerais de redação

- Verifique se todos os URLs estão entre colchetes, seguidos por parênteses, sem espaços extras ao redor ou dentro deles `[]()`.
- Verifique se todos os links relativos (ou seja, links para outros arquivos e pastas do repositório) começam com `./` referindo-se a um arquivo ou pasta localizada no diretório de trabalho atual ou `../` referindo-se a um arquivo ou pasta localizada em um diretório de trabalho pai.
- Verifique se todos os links relativos (ou seja, links para outros arquivos e pastas do repositório) têm um ID de rastreamento (ou seja, `?` ou `&` depois `wt.mc_id=` ou `WT.mc_id=`) no final. Os links para o diretório `translations/` gerado estão isentos de IDs de rastreamento, mas ainda devem apontar para arquivos existentes.
- Verifique se todos os URLs dos seguintes domínios _github.com, microsoft.com, visualstudio.com, aka.ms e azure.com_ têm um ID de rastreamento (ou seja, `?` ou `&` depois `wt.mc_id=` ou `WT.mc_id=`) no final.
- Verifique se seus links não incluem uma localidade específica de um país (ou seja, `/en-us/` ou `/en/`).
- Verifique se todas as imagens estão armazenadas na pasta `./images` .
- Verifique se as imagens têm nomes descritivos, usando caracteres em inglês, números e hifens.

## Fluxos de trabalho do GitHub

Para configurar a exportação em PDF e manter as dependências de TypeScript, consulte
[Ferramentas do repositório](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Ao enviar uma solicitação pull, quatro fluxos de trabalho diferentes serão acionados para validar as regras acima.
Basta seguir as instruções listadas aqui para passar nas verificações dos fluxos de trabalho.

- [Verificar caminhos relativos inválidos](#check-broken-relative-paths)
- [Verificar se os caminhos têm rastreamento](#check-paths-have-tracking)
- [Verificar se os URLs têm rastreamento](#check-urls-have-tracking)
- [Verificar se os URLs não têm localidade](#check-urls-dont-have-locale)

### Verificar caminhos relativos inválidos

Este fluxo de trabalho verifica se todos os caminhos relativos dos seus arquivos funcionam.
Este repositório é publicado no GitHub Pages. Portanto, tenha muito cuidado ao digitar os links que conectam tudo, para não direcionar ninguém ao lugar errado.

Para garantir que seus links funcionem corretamente, basta usar o VS Code para verificá-los.

Por exemplo, ao passar o cursor sobre qualquer link nos seus arquivos, será solicitado que você siga o link pressionando **Ctrl + clique**

![Captura de tela do recurso de seguir links no VS Code](../../translated_images/pt-BR/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Se você clicar em um link e ele não funcionar localmente, certamente o fluxo de trabalho será acionado e ele também não funcionará no GitHub.

Para corrigir esse problema, tente digitar o link com a ajuda do VS Code.

Ao digitar `./` ou `../` o VS Code solicitará que você escolha uma das opções disponíveis, de acordo com o que digitou.

![Captura de tela do VS Code selecionando um caminho relativo](../../translated_images/pt-BR/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Siga o caminho clicando no arquivo ou na pasta desejada e você terá certeza de que o caminho não está quebrado.

Depois de adicionar o caminho relativo correto, salve e envie suas alterações para que o fluxo de trabalho seja acionado novamente e verifique as alterações.
Se você passar na verificação, está tudo certo.

### Verificar se os caminhos têm rastreamento

Este fluxo de trabalho verifica se os caminhos relativos têm IDs de rastreamento, exceto os links para o diretório `translations/` . A verificação de caminhos inválidos ainda valida esses destinos de tradução.
Este repositório é publicado no GitHub Pages; por isso, precisamos rastrear a navegação entre os diferentes arquivos e pastas.

Para garantir que seus caminhos relativos tenham rastreamento, basta verificar se o texto a seguir aparece `?wt.mc_id=` no final do caminho.
Se ele for acrescentado aos seus caminhos relativos, você passará nesta verificação.

Caso contrário, você poderá receber o seguinte erro.

![Captura de tela de um comentário do GitHub mostrando caminhos sem rastreamento](../../translated_images/pt-BR/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Para corrigir esse problema, tente abrir o caminho do arquivo destacado pelo fluxo de trabalho e adicionar o ID de rastreamento ao final dos caminhos relativos.

Depois de adicionar o ID de rastreamento, salve e envie suas alterações para que o fluxo de trabalho seja acionado novamente e as verifique.
Se você passar na verificação, está tudo certo.

### Verificar se os URLs têm rastreamento

Este fluxo de trabalho verifica se todos os URLs da Web têm rastreamento.
Este repositório está disponível para todos; portanto, você precisa garantir que o acesso seja rastreado para saber de onde vem o tráfego.

Para garantir que seus URLs tenham rastreamento, basta verificar se o texto a seguir aparece `?wt.mc_id=` no final do URL.
Se ele for acrescentado aos seus URLs, você passará nesta verificação.

Caso contrário, você poderá receber o seguinte erro.

![Captura de tela de um comentário do GitHub mostrando URLs sem rastreamento](../../translated_images/pt-BR/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Para corrigir esse problema, tente abrir o caminho do arquivo destacado pelo fluxo de trabalho e adicionar o ID de rastreamento ao final dos URLs.

Depois de adicionar o ID de rastreamento, salve e envie suas alterações para que o fluxo de trabalho seja acionado novamente e as verifique.
Se você passar na verificação, está tudo certo.

### Verificar se os URLs não têm localidade

Este fluxo de trabalho verifica se os URLs da Web não incluem uma localidade específica de um país.
Este repositório está disponível para pessoas de todo o mundo; portanto, não inclua a localidade do seu país nos URLs.

Para garantir que seus URLs não incluam uma localidade de país, basta verificar se o texto a seguir aparece `/en-us/` ou `/en/` ou qualquer outra localidade de idioma em qualquer parte do URL.
Se o texto não estiver presente nos seus URLs, você passará nesta verificação.

Caso contrário, você poderá receber o seguinte erro.

![Captura de tela de um comentário do GitHub mostrando a inclusão da localidade de um país nos URLs](../../translated_images/pt-BR/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Para corrigir esse problema, tente abrir o caminho do arquivo destacado pelo fluxo de trabalho e remover dos URLs a localidade do país.

Depois de remover a localidade do país, salve e envie suas alterações para que o fluxo de trabalho seja acionado novamente e as verifique.
Se você passar na verificação, está tudo certo.

Parabéns! Entraremos em contato assim que possível com comentários sobre sua contribuição.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->