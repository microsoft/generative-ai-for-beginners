# Contribuindo

Este projeto aceita contribuições e sugestões. A maioria das contribuições exige que você
concorde com um Contrato de Licença de Contribuidor (CLA) declarando que você tem o direito de conceder,
e de fato concede, a nós os direitos de usar sua contribuição. Para saber mais, acesse
<https://cla.microsoft.com>.

> Importante: ao traduzir textos neste repositório, não use tradução automática. Verificaremos as traduções com a comunidade; portanto, candidate-se apenas a traduções para idiomas nos quais você tenha proficiência.

Ao enviar uma solicitação de pull request, um bot de CLA determinará automaticamente se você precisa
fornecer um CLA e identificará a solicitação de pull request adequadamente (por exemplo, com um rótulo ou comentário). Basta seguir as
instruções fornecidas pelo bot. Você só precisará fazer isso uma vez em todos os repositórios que usam nosso CLA.

## Código de Conduta

Este projeto adotou o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Para saber mais, leia as [Perguntas frequentes sobre o Código de Conduta](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ou entre em contato com [opencode@microsoft.com](mailto:opencode@microsoft.com) se tiver outras dúvidas ou comentários.

## Dúvidas ou problemas?

Não abra issues no GitHub para perguntas gerais de suporte; a lista do GitHub deve ser usada para solicitações de recursos e relatórios de bugs. Assim, podemos acompanhar com mais facilidade os problemas ou bugs reais do código e manter as discussões gerais separadas do código em si.

## Erros de digitação, problemas, bugs e contribuições

Ao enviar qualquer alteração para o repositório Generative AI for Beginners, siga estas recomendações.

* Sempre faça um fork do repositório para sua própria conta antes de fazer modificações
* Não combine várias alterações em uma única solicitação de pull request. Por exemplo, envie as correções de bugs e as atualizações da documentação em solicitações de pull request separadas
* Se sua solicitação de pull request apresentar conflitos de mesclagem, atualize sua cópia local da branch main para que ela corresponda à do repositório principal antes de fazer as modificações
* Se estiver enviando uma tradução, crie uma única solicitação de pull request com todos os arquivos traduzidos, pois não aceitamos traduções parciais do conteúdo
* Se estiver enviando uma correção de erro de digitação ou da documentação, você pode agrupar as alterações em uma única solicitação de pull request, quando apropriado

## Escopo editorial e produtos de terceiros

Este currículo se concentra nas tecnologias da Microsoft e em padrões abertos neutros em relação a fornecedores. As contribuições devem ter um objetivo educacional claro e não devem ter como finalidade principal introduzir ou promover um produto comercial de terceiros, serviço hospedado, roteador de modelos, SDK, servidor MCP ou outra oferta específica de um fornecedor.

Softwares de código aberto e dependências de terceiros podem ser mencionados quando forem necessários para explicar um padrão aberto ou um cenário de interoperabilidade, forem apresentados de maneira neutra e não tiverem como foco o produto ou endpoint hospedado de um fornecedor. Se sua contribuição proposta incluir um produto ou serviço específico de um fornecedor, abra uma issue e obtenha a aprovação dos responsáveis pela manutenção antes de enviar uma solicitação de pull request.

Os colaboradores devem informar qualquer vínculo relevante de emprego, propriedade, patrocínio ou outra afiliação com um produto ou serviço mencionado em sua contribuição. Não inclua afirmações sem respaldo sobre preços, desempenho, segurança, privacidade ou comparações. Por padrão, exemplos executáveis não devem transmitir dados dos alunos nem realizar ações públicas por meio de um serviço externo de terceiros.

## Orientações gerais de redação

- Certifique-se de que todos os URLs estejam entre colchetes, seguidos de parênteses, sem espaços extras ao redor ou dentro deles `[]()`.
- Certifique-se de que qualquer link relativo (ou seja, links para outros arquivos e pastas no repositório) comece com um `./` que indique um arquivo ou uma pasta localizado no diretório de trabalho atual ou um `../` que indique um arquivo ou uma pasta localizado em um diretório de trabalho pai.
- Certifique-se de que qualquer link relativo (ou seja, links para outros arquivos e pastas no repositório) tenha um ID de rastreamento (ou seja, `?` ou `&` depois `wt.mc_id=` ou `WT.mc_id=`) no final. Links para o diretório gerado `translations/` não precisam de IDs de rastreamento, mas ainda devem apontar para arquivos existentes.
- Certifique-se de que qualquer URL dos seguintes domínios _github.com, microsoft.com, visualstudio.com, aka.ms e azure.com_ tenha um ID de rastreamento (ou seja, `?` ou `&` depois `wt.mc_id=` ou `WT.mc_id=`) no final.
- Certifique-se de que seus links não contenham uma localização específica de um país (ou seja, `/en-us/` ou `/en/`).
- Certifique-se de que todas as imagens estejam armazenadas na `./images` pasta.
- Certifique-se de que as imagens tenham nomes descritivos, usando caracteres do inglês, números e hífens.

## Fluxos de trabalho do GitHub

Para saber mais sobre a configuração da exportação para PDF e a manutenção das dependências do TypeScript, consulte
[Ferramentas do repositório](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Ao enviar uma solicitação de pull request, quatro fluxos de trabalho diferentes serão acionados para validar as regras anteriores.
Basta seguir as instruções listadas aqui para que as verificações dos fluxos de trabalho sejam aprovadas.

- [Verificar links relativos quebrados](#check-broken-relative-paths)
- [Verificar se os caminhos têm rastreamento](#check-paths-have-tracking)
- [Verificar se os URLs têm rastreamento](#check-urls-have-tracking)
- [Verificar se os URLs não têm localização específica](#check-urls-dont-have-locale)

### Verificar links relativos quebrados

Este fluxo de trabalho garante que todos os caminhos relativos nos seus arquivos funcionem.
Este repositório é publicado no GitHub Pages, portanto, tenha muito cuidado ao digitar os links que conectam tudo, para não direcionar ninguém ao lugar errado.

Para garantir que seus links estejam funcionando corretamente, basta usar o VS Code para verificá-los.

Por exemplo, ao passar o cursor sobre qualquer link nos seus arquivos, você verá a opção de segui-lo pressionando **Ctrl + clique**

![Captura de tela do recurso de seguir links no VS Code](../../translated_images/pt-BR/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Se você clicar em um link e ele não funcionar localmente, com certeza o fluxo de trabalho será acionado e o link também não funcionará no GitHub.

Para corrigir esse problema, tente digitar o link com a ajuda do VS Code.

Ao digitar `./` ou `../` o VS Code solicitará que você escolha entre as opções disponíveis, de acordo com o que digitou.

![Captura de tela da seleção de caminho relativo no VS Code](../../translated_images/pt-BR/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Siga o caminho clicando no arquivo ou na pasta desejada para ter certeza de que ele não está quebrado.

Depois de adicionar o caminho relativo correto, salve e envie suas alterações para que o fluxo de trabalho seja acionado novamente e as verifique.
Se a verificação for aprovada, está tudo certo.

### Verificar se os caminhos têm rastreamento

Este fluxo de trabalho garante que os caminhos relativos tenham IDs de rastreamento, exceto os links para o diretório gerado `translations/` . A verificação de caminhos quebrados ainda valida esses destinos de tradução.
Este repositório é publicado no GitHub Pages, portanto, precisamos acompanhar a navegação entre os diferentes arquivos e pastas.

Para garantir que seus caminhos relativos tenham rastreamento, basta verificar se o texto a seguir aparece `?wt.mc_id=` no final do caminho.
Se ele estiver anexado aos seus caminhos relativos, essa verificação será aprovada.

Caso contrário, você poderá receber o seguinte erro.

![Captura de tela de comentário do GitHub sobre caminhos sem rastreamento](../../translated_images/pt-BR/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Para corrigir esse problema, tente abrir o caminho do arquivo destacado pelo fluxo de trabalho e adicionar o ID de rastreamento ao final dos caminhos relativos.

Depois de adicionar o ID de rastreamento, salve e envie suas alterações para que o fluxo de trabalho seja acionado novamente e as verifique.
Se a verificação for aprovada, está tudo certo.

### Verificar se os URLs têm rastreamento

Este fluxo de trabalho garante que todos os URLs da Web tenham rastreamento.
Este repositório está disponível para todos; por isso, você precisa acompanhar os acessos para saber de onde vem o tráfego.

Para garantir que seus URLs tenham rastreamento, basta verificar se o texto a seguir aparece `?wt.mc_id=` no final do URL.
Se ele estiver anexado aos seus URLs, essa verificação será aprovada.

Caso contrário, você poderá receber o seguinte erro.

![Captura de tela de comentário do GitHub sobre URLs sem rastreamento](../../translated_images/pt-BR/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Para corrigir esse problema, tente abrir o caminho do arquivo destacado pelo fluxo de trabalho e adicionar o ID de rastreamento ao final dos URLs.

Depois de adicionar o ID de rastreamento, salve e envie suas alterações para que o fluxo de trabalho seja acionado novamente e as verifique.
Se a verificação for aprovada, está tudo certo.

### Verificar se os URLs não têm localização específica

Este fluxo de trabalho garante que nenhum URL da Web contenha uma localização específica de um país.
Este repositório está disponível para pessoas do mundo todo; por isso, você precisa garantir que os URLs não incluam a localização do seu país.

Para garantir que seus URLs não contenham a localização de um país, basta verificar se o texto a seguir `/en-us/` ou `/en/` ou qualquer outra localização de idioma aparece em qualquer parte do URL.
Se esse texto não estiver presente nos seus URLs, essa verificação será aprovada.

Caso contrário, você poderá receber o seguinte erro.

![Captura de tela de comentário do GitHub sobre localização de país](../../translated_images/pt-BR/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Para corrigir esse problema, tente abrir o caminho do arquivo destacado pelo fluxo de trabalho e remover a localização do país dos URLs.

Depois de remover a localização do país, salve e envie suas alterações para que o fluxo de trabalho seja acionado novamente e as verifique.
Se a verificação for aprovada, está tudo certo.

Parabéns! Entraremos em contato com você o mais rápido possível para dar um retorno sobre sua contribuição.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->