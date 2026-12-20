# Construindo Aplicações de Geração de Imagens

[![Construindo Aplicações de Geração de Imagens](../../../translated_images/pt-BR/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

Há mais em LLMs do que geração de texto. Você também pode gerar imagens a partir de descrições em texto. Imagens como uma modalidade são úteis em MedTech, arquitetura, turismo, desenvolvimento de jogos, marketing e muito mais. Nesta lição, analisamos os modelos de **GPT Image** atuais e construímos um app de geração de imagens.

## Introdução

A geração de imagens permite transformar um comando em linguagem natural em uma figura. Nesta lição, trabalhamos com a família de modelos **`gpt-image`** da OpenAI - a geração atual dos modelos de imagem disponíveis no **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** e na plataforma OpenAI. Esses modelos substituem os antigos modelos DALL·E (DALL·E 2/3 são legados).

Ao longo da lição usamos uma startup fictícia, **Edu4All**, que constrói ferramentas de aprendizado. A equipe quer gerar ilustrações para tarefas e materiais de estudo.

## Objetivos de aprendizado

Ao final desta lição você será capaz de:

- Explicar o que é geração de imagens e onde ela é útil.
- Entender a família de modelos `gpt-image` e como ela difere dos modelos legados DALL·E.
- Construir um app de geração de imagens em Python (e TypeScript / .NET).
- Editar imagens e aplicar salvaguardas com metaprompts.

## O que é geração de imagens?

Modelos de geração de imagem criam imagens a partir de um comando em texto. Modelos modernos como `gpt-image` são construídos com técnicas de transformador + difusão: o modelo aprende a relação entre texto e imagem durante o treinamento, então, dado um comando, ele "limpa o ruído" iterativamente a partir de ruído aleatório até formar uma imagem que corresponde à descrição.

Duas famílias bem conhecidas de modelos de imagem são:

- **`gpt-image` (OpenAI)** - a geração atual, usada nesta lição. Suporta geração texto-para-imagem e edição de imagens (pintura com máscara).
- **Midjourney** - modelo popular de terceiros com seu próprio serviço e fluxo via Discord.

> Modelos OpenAI antigos - **DALL·E 2** e **DALL·E 3** - são legados. DALL·E 3 não está mais disponível para novos deployments e recursos como `create_variation` existiam só no DALL·E 2. Use os modelos `gpt-image` para novas aplicações.

### Qual modelo `gpt-image` devo usar?

**Revisão do ciclo de vida, 11 de dezembro de 2026:** Os exemplos em Python e TypeScript agora usam **`gpt-image-2.5-flare`**, com os formatos de solicitação de geração e edição descritos abaixo. Flare é a opção rápida para imagens do dia a dia; usamos qualidade média em vez da configuração máxima, mais cara. Esta migração remove o encerramento do OpenAI direto `gpt-image-2` , mas não **garante que não haverá descontinuação até 11 de junho de 2027**. O Azure e o OpenAI direto têm cronogramas diferentes.

| Modelo | Observações |
| --- | --- |
| **`gpt-image-2.5-flare`** | Nova opção de exemplo. O cronograma geral do Azure lista a versão `2026-09-09`, GA, com aposentadoria em 9 de setembro de 2027; a referência da API Images lista o snapshot `2026-09-08`. Verifique a versão exata da implantação e o SKU, em vez de tratar essas datas como equivalentes. O OpenAI direto usa o snapshot `gpt-image-2.5-flare-2026-09-08`, sem encerramento anunciado no cronograma consultado; isso não é uma garantia de seis meses. |
| `gpt-image-2` | Opção de exemplo anterior. A versão do Azure `2026-04-21` será aposentada em 21 de outubro de 2027. O OpenAI direto a descontinuou e a encerrará em 10 de fevereiro de 2027. |
| `gpt-image-2.5-sunburst` | Outra opção GA do Azure no cronograma. Não é necessária para este exercício; avalie o custo e a qualidade antes de mudar. |
| `gpt-image-1.5` | A aposentadoria no Azure em 16 de junho de 2027 deixa apenas cinco dias além do limite, não uma garantia de que não será descontinuada. O OpenAI direto a encerrou em 1º de dezembro de 2026. |
| `gpt-image-1-mini` | O Azure a aposentará em 7 de abril de 2027; o OpenAI direto a encerrou em 1º de dezembro de 2026. Não é uma substituta para este período. |
| `gpt-image-1` | A oferta de prévia do Azure foi aposentada em 28 de outubro de 2026. Não a implante. |

O Azure documenta o Flare no v1 [endpoint de geração](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) e [endpoint de edição](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Ambos aceitam `1024x1024`, `quality="medium"` e `output_format="png"` e retornam dados de imagem em base64. Não envie o legado `response_format` como parâmetro. O [cartão do modelo OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) confirma a geração, a edição e o inpainting no snapshot direto da OpenAI.

Antes do provisionamento, conclua a [análise do ciclo de vida do provedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), incluindo datas de descontinuação para novos clientes, disponibilidade regional e custo. Os formatos da API foram verificados com base na documentação e em testes offline, não em uma implantação de imagem ativa.

**O laboratório ao vivo continua bloqueado durante esta janela de revisão.** Nenhuma entrada do Flare foi
retornada no catálogo regional do recurso de teste verificado, e nenhum modelo de imagem foi
implantado. A política de imagens da Direct OpenAI prevê um aviso mínimo de três meses para descontinuação,
não de seis meses. As instruções abaixo preservam o exercício de geração e
edição para uma implantação aprovada separadamente; nem bytes de PNG simulados
nem a geração de texto do Foundry Local verificam este laboratório de imagens.

> **Importante:** modelos `gpt-image` retornam a imagem gerada como **base64** (`b64_json`), não como URL. Seu código decodifica a string base64 em bytes e salva a imagem - não há URL para baixar.

## Configuração

Você pode executar os exemplos contra o **Azure OpenAI no Microsoft Foundry** (os exemplos `aoai-*`) ou a **plataforma OpenAI** (os exemplos `oai-*`).

### 1. Crie e faça o deploy de um modelo

Para o Azure, selecione uma implantação do `gpt-image-2.5-flare` após verificar a versão exata, a região e o ciclo de vida acima. Use o [guia para criar um recurso](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) se você ainda não tiver um recurso compatível. Para usar o OpenAI diretamente, confirme o acesso a `gpt-image-2.5-flare-2026-09-08`. As solicitações de imagens geram cobranças; o script do OpenAI direto faz uma solicitação de geração e uma de edição.

### 2. Configure seu `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Encontre esses valores na **Implantações** página do seu recurso no [portal do Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Mantenha a implantação de imagem separada de `AZURE_OPENAI_DEPLOYMENT`, que outras lições usam para texto. Os scripts autônomos do Azure e o aplicativo TypeScript ainda aceitam a variável antiga como alternativa para configurações existentes somente de imagem.

Para usar o OpenAI diretamente, defina `OPENAI_API_KEY`. Por padrão, o script usa o snapshot datado do Flare; defina `OPENAI_IMAGE_MODEL` somente ao escolher intencionalmente outro modelo de imagem compatível e com ciclo de vida revisado.

### 3. Instale as bibliotecas

Crie um `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Então crie e ative um ambiente virtual e instale:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Construa o app

Crie `app.py` com o código abaixo. Ele gera uma imagem e salva como PNG.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

Execute com `python app.py`. Você terá um PNG salvo em `images/`.

> Cada chamada a `images.generate` produz uma imagem diferente para o mesmo comando - modelos de imagem não usam o parâmetro `temperature` (isso é para controle de geração de texto). Para variedade, chame a API novamente; para menos variedade, faça seu comando mais específico.

## Editando imagens

`gpt-image` os modelos podem **editar** uma imagem existente: forneça a imagem e, opcionalmente, uma **máscara** (que marca a área a ser alterada), e um prompt que descreva a alteração. Como na geração, as edições são retornadas em base64. Uma máscara deve ser um PNG com menos de 4 MB, ter as mesmas dimensões da imagem de entrada e usar pixels transparentes na área a ser alterada.

Execute este exemplo no diretório da lição para usar a imagem do lounge e a máscara correspondente em `images/`. Ele usa o mesmo cliente e a mesma implantação do exemplo de geração. Use `images.edit`, não o DALL-E descontinuado `images.create_variation` operação.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/pt-BR/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/pt-BR/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/pt-BR/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Definindo limites com metaprompts

Quando você consegue gerar imagens, precisa de salvaguardas para que seu app não produza conteúdo inseguro ou fora da marca. Um **metaprompt** é um texto que você antepõe ao comando do usuário para limitar a saída do modelo.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# passe `prompt` para client.images.generate(...)
```

Cada imagem agora é gerada dentro dos limites definidos pelo metaprompt. Combine isso com os filtros de conteúdo integrados no Microsoft Foundry para defesa em profundidade.

## Tarefa - vamos ajudar os estudantes

Estudantes da Edu4All precisam de imagens para suas avaliações. Construa um app que gere imagens de **monumentos** (quais monumentos fica a seu critério) colocados em contextos diferentes e criativos - por exemplo, um ponto turístico famoso ao pôr do sol com uma criança olhando.

Experimente você mesmo, depois compare com as soluções de referência:

- **Python (Azure) solução:** Compare seu trabalho com [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) aplicativo:** Explore o exemplo completo de geração em [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) aplicativo:** Veja o exemplo direto da OpenAI em [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) aplicativo:** Explore [o projeto de geração de imagens](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) notebook:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) mantém o caminho antigo do SDK. O contrato de solicitação do Flare e o ambiente de execução ainda precisam ser validados; use o exemplo v1 em Python ou TypeScript para esta migração.

Para praticar com orientação, siga os notebooks na [pasta Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` para Azure ou `oai-assignment.ipynb` para OpenAI.

## Ótimo trabalho! Continue seu aprendizado

Depois de completar esta lição, confira nossa [coleção de Aprendizado em IA Generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar aprimorando seus conhecimentos em IA Generativa!

Vá para a lição 10 para continuar aprendendo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->