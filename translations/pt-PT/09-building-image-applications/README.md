# Construir Aplicações de Geração de Imagens

[![Construir Aplicações de Geração de Imagens](../../../translated_images/pt-PT/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

Há mais nos LLM do que a geração de texto. Também pode gerar imagens a partir de descrições em texto. As imagens, como modalidade, são úteis em MedTech, arquitetura, turismo, desenvolvimento de jogos, marketing e muito mais. Nesta lição, exploramos os modelos **GPT Image** atuais e construímos uma aplicação de geração de imagens.

## Introdução

A geração de imagens permite transformar um prompt em linguagem natural numa imagem. Nesta lição, trabalhamos com a família de modelos **`gpt-image`** da OpenAI — a geração atual de modelos de imagem disponível na **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** e na plataforma OpenAI. Estes modelos substituem os modelos mais antigos DALL·E (DALL·E 2/3 são legado).

Ao longo da lição usamos uma startup fictícia, a **Edu4All**, que desenvolve ferramentas de aprendizagem. A equipa quer gerar ilustrações para trabalhos e materiais de estudo.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Explicar o que é geração de imagens e onde é útil.
- Compreender a família de modelos `gpt-image` e como se diferencia dos modelos antigos DALL·E.
- Construir uma aplicação de geração de imagens em Python (e TypeScript / .NET).
- Editar imagens e aplicar salvaguardas com metaprompts.

## O que é geração de imagens?

Modelos de geração de imagens criam imagens a partir de um prompt em texto. Modelos modernos como o `gpt-image` são construídos com técnicas de transformer + difusão: o modelo aprende a relação entre texto e imagens durante o treino e, dado um prompt, "desruge" iterativamente o ruído aleatório numa imagem que corresponde à descrição.

Duas famílias bem conhecidas de modelos de imagem são:

- **`gpt-image` (OpenAI)** - a geração atual, usada nesta lição. Suporta geração texto-para-imagem e edição de imagem (inpainting com máscara).
- **Midjourney** - um modelo de terceiros popular com seu próprio serviço e fluxo de trabalho baseado no Discord.

> Modelos de imagem OpenAI mais antigos - **DALL·E 2** e **DALL·E 3** - são legado. O DALL·E 3 já não está disponível para novas implementações, e funcionalidades como `create_variation` existiam apenas no DALL·E 2. Use os modelos `gpt-image` para novas aplicações.

### Qual modelo `gpt-image` devo usar?

**Revisão do ciclo de vida, 11 de dezembro de 2026:** Os exemplos de Python e TypeScript utilizam agora **`gpt-image-2.5-flare`**, com os formatos de pedido de geração e edição descritos abaixo. Flare é a opção rápida para imagens do dia a dia; utilizamos qualidade média em vez da configuração máxima, mais dispendiosa. Esta migração elimina a utilização direta da OpenAI `gpt-image-2` encerramento, mas não **garante que não haverá descontinuação até 11 de junho de 2027**. O Azure e a OpenAI direta têm calendários diferentes.

| Modelo | Notas |
| --- | --- |
| **`gpt-image-2.5-flare`** | Nova opção de exemplo. O calendário geral do Azure indica a versão `2026-09-09`, GA, descontinuação em 9 de setembro de 2027; a referência da Images API indica o snapshot `2026-09-08`. Verifique a versão de implementação e o SKU exatos, em vez de tratar essas datas como equivalentes. A versão direta da OpenAI usa o snapshot `gpt-image-2.5-flare-2026-09-08`, sem encerramento anunciado no calendário consultado; isso não constitui uma garantia de seis meses. |
| `gpt-image-2` | Opção de exemplo anterior. A versão do Azure `2026-04-21` é descontinuada a 21 de outubro de 2027. A OpenAI descontinuou essa versão e encerra-a a 10 de fevereiro de 2027. |
| `gpt-image-2.5-sunburst` | Outra opção GA do Azure no calendário. Não é necessária para este exercício; avalie o custo e a qualidade antes de mudar. |
| `gpt-image-1.5` | A descontinuação do Azure a 16 de junho de 2027 deixa apenas cinco dias após o prazo-limite, não constitui uma garantia de que não será descontinuada. A OpenAI encerrou-a a 1 de dezembro de 2026. |
| `gpt-image-1-mini` | O Azure descontinua-a a 7 de abril de 2027; a OpenAI encerrou-a a 1 de dezembro de 2026. Não é uma substituta para este período. |
| `gpt-image-1` | A oferta de pré-visualização do Azure foi descontinuada a 28 de outubro de 2026. Não a implemente. |

A documentação do Azure descreve o Flare no endpoint v1 [de geração](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) e [de edição](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Ambos aceitam `1024x1024`, `quality="medium"` e `output_format="png"` e devolvem dados de imagem em base64. Não envie o parâmetro legado `response_format` parâmetro. O [cartão do modelo OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) confirma a geração, a edição e o preenchimento (inpainting) para a versão direta do OpenAI.

Antes do aprovisionamento, conclua a [análise do ciclo de vida do fornecedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), incluindo as datas de descontinuação para novos clientes, a disponibilidade regional e o custo. Os formatos da API foram verificados com base na documentação e em testes offline, não numa implementação de imagem em produção.

**O laboratório em direto continua bloqueado durante esta janela de revisão.** Não foi
devolvida uma entrada Flare no catálogo regional do recurso de teste verificado, e nenhum modelo de imagem foi
implementado. A política de imagens da OpenAI Direct estabelece um aviso mínimo de retirada de três meses,
não de seis meses. As instruções abaixo preservam o exercício de geração e
edição para uma implementação aprovada separadamente; nem bytes PNG simulados
nem a geração de texto do Foundry Local verificam este laboratório de imagens.

> **Importante:** os modelos `gpt-image` devolvem a imagem gerada em **base64** (`b64_json`), não como URL. O seu código decodifica a string base64 para bytes e grava a imagem – não há URL para descarregar.

## Configuração

Pode executar os exemplos contra o **Azure OpenAI na Microsoft Foundry** (os exemplos `aoai-*`) ou a **plataforma OpenAI** (os exemplos `oai-*`).

### 1. Criar e implementar um modelo

Para o Azure, selecione uma `gpt-image-2.5-flare` implementação depois de verificar acima a versão exata, a região e o ciclo de vida. Use o [guia para criar um recurso](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) se ainda não tiver um recurso compatível. No caso da OpenAI direta, confirme o acesso a `gpt-image-2.5-flare-2026-09-08`. Os pedidos de imagens são cobrados; o script da OpenAI direta faz um pedido de geração e um pedido de edição.

### 2. Configure o seu `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Encontre estes valores na **Implementações** página do seu recurso no [portal Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Mantenha a implementação de imagem separada de `AZURE_OPENAI_DEPLOYMENT`, que outras lições utilizam para texto. Os scripts Azure autónomos e a aplicação TypeScript continuam a aceitar a variável antiga como alternativa para configurações existentes apenas de imagem.

Para utilizar diretamente o OpenAI, defina `OPENAI_API_KEY`. O script utiliza por predefinição o instantâneo Flare datado; defina `OPENAI_IMAGE_MODEL` apenas quando escolher intencionalmente outro modelo de imagem compatível e sujeito a uma análise do ciclo de vida.

### 3. Instale as bibliotecas

Crie um `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Depois crie e ative um ambiente virtual e instale:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Construir a aplicação

Crie o ficheiro `app.py` com o código seguinte. Ele gera uma imagem e guarda-a como PNG.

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

Execute com `python app.py`. Vai obter um PNG guardado na pasta `images/`.

> Cada chamada a `images.generate` produz uma imagem diferente para o mesmo prompt - modelos de imagem não usam o parâmetro `temperature` (que é um controlo de geração de texto). Para obter variedade, basta chamar a API novamente; para reduzir variedade, torne o seu prompt mais específico.

## Editar imagens

`gpt-image` os modelos podem **editar** uma imagem existente: forneça a imagem e, opcionalmente, uma **máscara** (que assinala a área a alterar), e um prompt que descreva a alteração. Tal como na geração, as edições são devolvidas em base64. Uma máscara tem de ser um PNG com menos de 4 MB, ter as mesmas dimensões que a imagem de entrada e utilizar píxeis transparentes na área a alterar.

Execute este exemplo a partir do diretório da lição para utilizar a imagem da sala de estar e a máscara correspondente em `images/`. Utiliza o mesmo cliente e a mesma implementação do exemplo de geração. Utilize `images.edit`, e não o DALL-E descontinuado como `images.create_variation` operação.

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
  <img src="../../../translated_images/pt-PT/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/pt-PT/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/pt-PT/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Definir limites com metaprompts

Quando já consegue gerar imagens, precisa de limites para que a sua aplicação não produza conteúdo inseguro ou fora da marca. Um **metaprompt** é o texto que antepõe ao prompt do utilizador para limitar a saída do modelo.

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

Agora cada imagem é gerada dentro dos limites definidos pelo metaprompt. Combine isto com os filtros de conteúdo integrados na Microsoft Foundry para defesa em profundidade.

## Tarefa – vamos capacitar os estudantes

Os estudantes da Edu4All precisam de imagens para as suas avaliações. Construa uma aplicação que gere imagens de **monumentos** (quais monumentos fica ao seu critério) colocados em diferentes contextos criativos – por exemplo, um marco famoso ao pôr do sol com uma criança a observar.

Experimente você mesmo e depois compare com as soluções de referência:

- **Python (Azure) solução:** Compare o seu trabalho com [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) aplicação:** Explore o exemplo completo de geração em [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) aplicação:** Consulte o exemplo direto de OpenAI em [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) aplicação:** Explore [o projeto de geração de imagens](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **..NET (Azure) bloco de notas:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) continua a utilizar o caminho antigo do SDK. O respetivo contrato de pedido Flare e o runtime ainda têm de ser validados; para esta migração, utilize o exemplo v1 em Python ou TypeScript.

Para praticar com orientação, explore os notebooks na [pasta Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` para Azure ou `oai-assignment.ipynb` para OpenAI.

## Excelente trabalho! Continue a aprender

Depois de concluir esta lição, explore a nossa [coleção de Aprendizagem de IA Generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar a aprofundar os seus conhecimentos em IA Generativa!

Vá para a lição 10 para continuar a aprender.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->