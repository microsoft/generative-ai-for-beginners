[![AI 代理課堂影片 (於 2026 年 12 月更新前錄製)](../../../translated_images/zh-HK/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# 建構 AI 代理

## 簡介

AI 代理結合語言模型、工具和對話狀態。代理不只會
建議應採取的行動，還可以選擇可用的工具、檢視結果，並
決定下一步。你作為開發人員，會決定代理可以採取哪些行動。

本課堂會介紹 Microsoft 平台上的三個互補建構模組：

- **Microsoft Agent Framework**: 以 Python 或 .NET 編寫及協調代理。
- **Foundry Agent Service**: 使用受控服務管理代理定義、對話和工具。
- **Microsoft Foundry Models**: 探索及部署代理會呼叫的模型。

原影片介紹的是較早期的架構。請按照以下範例了解
目前的實作方式。產品和套件資訊已於 **2026 年 12 月 4 日**.

## 學習目標

完成本課堂後，你將能夠：

- 解釋代理的 **LLM + 狀態 + 工具** 定義。
- 使用具型別的函式工具和 Microsoft Entra ID 驗證，建構 Agent Framework 代理。
- 保留對話狀態並協調多個代理。
- 選擇自行執行代理應用程式，還是使用 Foundry Agent Service。
- 評估代理行為，並透過權限和人工核准保護工具。

## 甚麼是 AI 代理？

**AI 代理讓大型語言模型 (LLM) 能夠執行任務，方法是讓模型存取
狀態和工具.**

![代理結合語言模型、對話狀態和工具，以處理使用者的要求。](../../../translated_images/zh-HK/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

<strong>大型語言模型</strong> －模型會解讀要求，並建議下一步行動。
Foundry 目錄中的範例包括 `gpt-5-mini` (版本 `2025-08-07`),
`gpt-5.4-mini` (版本 `2026-03-17`) 和 `Llama-3.3-70B-Instruct`。這些模型已
正式推出 (（GA）) ，如已核對的
[模型生命週期表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
所示。正式推出不代表模型在所有地區均可用，或與所有工具相容。本課堂
使用課程預設模型，並以你選擇的名稱 `gpt-5-mini`部署。

<strong>狀態</strong> －對話記錄、工具結果和應用程式資料會為下一輪對話提供
上下文。狀態與模型訓練並不相同，而且不會
在程序重新啟動後自動保留。

<strong>工具</strong> －函式、搜尋服務、API 或其他代理可執行特定任務。
模型會要求呼叫工具；你的應用程式或服務會執行該工具。
向模型提供工具，並不代表模型可以繞過應用程式的存取控制。

## 何時使用代理

如果任務中的下一步取決於過程中發現的資訊，代理便很有用。
教育助理可以擷取課程指引、檢查課堂先修條件，並
向學員提出澄清問題。支援代理可以診斷問題，並草擬
工單供人員核准。

固定計算或可預測的流程，應使用一般程式碼。如果只需要根據文件提供答案，
可使用檢索和單次模型呼叫。多個代理會增加延遲、成本和故障模式：先從一個代理開始，只有在有明確理由時才增加代理。
只在有明確理由時才增加代理。

| 你的需求 | 合適的起點 | 由你負責管理的項目 |
| --- | --- | --- |
| 自訂 Python//.NET 邏輯、明確工作流程和本機工具 | Microsoft Agent Framework | 你的應用程式、代管環境、狀態儲存和遙測 |
| 受控代理定義、服務端工具和對話 | Foundry Agent Service | 代理設定、存取權、評估和連線資源；Foundry 負責運作代理服務 |
| 現有的圖形架構應用程式或其他生態系統 | 其他架構，例如 LangGraph | 你的應用程式和架構整合；Foundry 仍可提供模型 |

這些選項並非互不相容。Agent Framework 可以呼叫 Foundry Agent Service，
而 Agent Framework 程式碼亦可封裝為由 Foundry 代管的代理。

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
提供 Microsoft、OpenAI 和其他供應商的模型目錄。請查看
模型資訊卡，了解其授權、生命週期、支援的 API、工具呼叫、地區和定價。
不要假設只更改模型名稱，就能保持代理行為不變。

### 部署模型並進行驗證

1. 按照 [課程供應商設定指引](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   和 [Foundry 資源快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   在 Azure 訂用帳戶中建立 Foundry 資源和專案。
2. 在 [Foundry 目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   中選擇 `gpt-5-mini` ，並使用可用的 **Global Standard** 部署來部署模型。
   記下 <strong>部署名稱</strong>, 而不只是目錄中的模型 ID。
3. 從專案的歡迎 <strong>概覽頁面</strong> 複製/專案端點。其格式類似
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. 請管理員在適當的 Foundry 範圍中，授予你 **Foundry User** 角色 (（之前稱為 **Azure AI User**) ）
   ，以便呼叫模型和代理。建立資源或部署需要額外
   權限；請參閱 [快速入門的先決條件](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. 安裝 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   後執行 `az login`，並選擇預期使用的訂用帳戶。 `az account set --subscription <subscription-id>`.
   範例會使用 `AzureCliCredential` 作為本機設定。在 Azure 中，建議使用經過適當
   設定的受控識別，而非開發人員的 CLI 工作階段。

> [!IMPORTANT]
> Foundry 是探索模型的簡便方式， <strong>但不代表推論服務免費</strong>.
> 執行範例前，請先查看試用資格、訂用帳戶收費、模型和工具費用，以及配額。
> 設定預算，並移除不再需要的資源。

### 了解部署選項

**無伺服器 API** 是指由 Microsoft 負責運作推論基礎結構。在此
選項中， **Standard** 部署按 token 收費，而 **Provisioned** 部署會
預留輸送量容量。Global、Data Zone 和按地理位置劃分的選項會影響
推論的處理地點。本練習通常不需要 Provisioned 容量。
受控運算是另一個選項，適用於需要專用運算資源的模型。
請參閱 [部署類型比較](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, 版本 `2025-11-18`已正式推出（GA），會在受支援的底層
模型之間作出選擇。它不能取代對工具相容性的檢查或結果評估。
本課堂請使用特定部署，讓比較結果更容易理解。

> [!NOTE]
> **以前用過 GitHub Models？以下說明如何轉換.** 該服務已於
> **2026 年 7 月 30 日**, 退役，其推論 API 亦不再提供。請建立 Foundry 專案、部署
> 模型、更換端點，並以 Entra ID 驗證取代舊有的模型存取權杖。
> 請從環境中移除舊有的模型存取密碼。
> 請參閱 [官方遷移指南](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

以下是遷移方式比較， <strong>並非可執行的舊版範例</strong>:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

完整的 [模型存取範例](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) 會載入 `.env`、進行驗證、
呼叫已部署的模型，並關閉用戶端。專案端點和資源
端點並不相同：不要猜測並將專案路徑附加到資源端點。

**API 金鑰替代方案:** 現有課程範例使用資源的 `/openai/v1/`
端點時，可以從 `AZURE_INFERENCE_CREDENTIAL` 將金鑰傳遞給 OpenAI 用戶端。
本課堂不採用此方式作為預設做法。不要將金鑰當作 Entra 認證傳遞，亦不要假設
資源金鑰可授權存取專案的代理管理 API。

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
是 Microsoft 的開源架構，適用於以 Python 和
.NET 建構代理及多代理工作流程。本課堂建議以此作為 Microsoft 程式碼優先的起點。
此架構會在你的應用程式中執行；選用此架構並不會自動代管你的
程式碼或保存你的狀態。

### 設定本課堂

新環境請使用 **Python 3.14.11** ； **Python 3.12** 是課程要求的最低版本。
請將本課堂固定版本的 Agent Framework 套件安裝在獨立的虛擬環境中，
不要與課程根目錄的依賴套件混用。

在 `17-ai-agents`中，按照
[本機設定指引](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)建立並啟用虛擬環境，然後執行：

```bash
python -m pip install -r python/requirements.txt
```

複製 [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 至 `.env` <strong>本課堂目錄中的檔案</strong>, ，然後設定
`FOUNDRY_PROJECT_ENDPOINT` 和 `FOUNDRY_MODEL` 為你的專案端點和部署
名稱。你不需要模型 API 金鑰。Python 指令碼會載入這個指定檔案，且不會
覆寫現有的環境變數。

範例會固定使用 `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` 和
`python-dotenv==1.2.4`。升級前請查看
[PyPI 套件](https://pypi.org/project/agent-framework-foundry/1.16.2/)
和 [上游存放庫](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
，因為各套件版本並非完全一致。

### 單一代理搭配具型別的函式工具

執行完整的 [Python 範例](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

這個 `get_course_policy(topic: str) -> str` 函式會傳回一項簡短且標示清晰的
虛構教育政策。 `@tool` 裝飾器、參數註釋和文件字串
會向模型描述此工具。 `FoundryChatClient` 會使用
`AzureCliCredential`; `Agent` 連線至你的專案，並處理工具呼叫循環。

這是一個內容固定、唯讀的工具，並非即時的校園政策服務。
在實際應用程式中，請驗證工具引數，並在工具內獨立執行已登入使用者的
權限檢查，不要依賴模型的指示。

如要執行對應的 .NET 範例，請安裝 **..NET 8 SDK 或更新版本**, 然後在
`17-ai-agents`中執行：

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) 會使用 `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` 和 `DefaultAzureCredential`，並載入相同的課堂 `.env`.
專案 [檔案](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 會固定使用 `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 和 `dotenv.net` 4.2.0.
。 [NuGet 套件](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
會引入 Agent Framework 核心依賴套件。

### 執行緒、工作階段和持續性

較舊的教學會將對話容器稱為 *thread*. 在目前的 Agent Framework
API 中，該容器稱為 **AgentSession**. 多輪對話之間請重用工作階段，否則
後續對話可能會失去上下文。

Python 範例會使用 `agent.create_session()`建立工作階段並進行兩輪對話，
再使用 `session.to_dict()` 將其序列化，並使用 `AgentSession.from_dict()`.
還原。再次執行即可繼續已儲存的工作階段。對應的 .NET 範例會使用
`CreateSessionAsync()`建立工作階段、使用 `SerializeSessionAsync()` 將其序列化，並使用
`DeserializeSessionAsync()`.

還原。範例會將狀態儲存在本課堂的忽略 `.state` 目錄中。這是
教學上的方便做法， **而非適用於多名使用者的持續性設計。**. 請保護並加密
正式環境的儲存空間，設定保留期限，並在/繼續對話前檢查使用者
的租用戶擁有權。本機工作階段可能會參照伺服器端記錄；儲存該參照
並不等同於獨立備份服務中的資料。
請參閱 [工作階段儲存指引](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP 和代管工具

此 [選用工具範例](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) 展示兩種不同的選項：

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** 會在服務管理的環境中執行 Python，而非在你的
手提電腦上執行。它可以計算統計數據或製作圖表，並會產生獨立的工具費用。
範例使用 `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (（MCP）)** 透過標準介面提供工具。
`FoundryChatClient.get_mcp_tool()` 會指示 Foundry 呼叫遠端 MCP 伺服器。
範例只允許使用 `microsoft_docs_search` Microsoft Learn 公開伺服器上的搜尋功能
，並明確允許自動執行這項唯讀搜尋。它不會
授權使用任意工具或私人資料。遠端 MCP 伺服器仍需要有人負責運作：代管的
工具 <em>執行</em> 並不代表 Foundry 會代管所有
第三方 MCP 伺服器。

如工具會產生副作用，請在執行前要求核准，並實作完整的核准往返流程。
切勿對不受信任的 MCP 伺服器一律啟用自動核准。
請參閱 [代管 MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### 多代理工作流程

目前的 Python 協調建構器包括 `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` 和 `GroupChatBuilder` 。 `agent_framework.orchestrations`.
循序處理會沿流程傳遞上下文；並行處理會分派工作；交接會轉移控制權；群組聊天則會協調共同討論。
群組聊天則會協調共同討論。
請先參閱 [順序工作流程教學](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
再加入較複雜的模式。

完整的 [商務會議範例](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 採用順序
工作流程：教學主管、工程主管，然後是主席。每位參與者都會看到
之前的討論，而主席會總結尚未解決的問題，不會
假裝商務決策已獲批准。

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry 可觀測性

Python 代理程式和工作流程會呼叫 `configure_otel_providers()`。如要檢查追蹤記錄
，請在課程中設定 `ENABLE_CONSOLE_EXPORTERS=true` 。如要使用收集器， `.env`，
請設定 `OTEL_EXPORTER_OTLP_ENDPOINT` 以及適用的匯出器驗證。
請勿啟用敏感內容擷取：提示、學員資料和工具結果
可能包含個人資料。

將 Application Insights 連線至 Foundry 專案， <strong>並不會</strong> 自動為你的
本機應用程式設定遙測。請設定應用程式的匯出器，將
追蹤記錄傳送出去，並使用 Foundry 追蹤/評估工具選擇、失敗、延遲、
成本和答案質素。請參閱 [Python 和 .NET 可觀測性指南](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
是用於建置、部署和營運代理程式的受管理平台。 **提示
代理程式** 會儲存具版本管理的定義，內容包括 (模型、指示和工具) ，並託管於 Foundry。
而 <strong>託管代理程式</strong> 則會封裝你自己的程式碼，並在 Foundry 管理的基礎結構上執行。
至於 <strong>臨時代理程式</strong>, （例如我們的 Agent Framework 範例），其定義會保留
在你的應用程式中，同時呼叫 Foundry 專案 Responses API。

如果模型、指示和受管理工具已足夠，請選用受管理提示代理程式。
如果需要自訂應用程式邏輯、本機工具或自行控制託管方式，請選用自己的 Agent Framework 程序。
這些方式可以共用模型和服務端工具；它們並非互相競爭的 SDK。
。」

### 在專案中建立代理程式

在 Foundry 入口網站中開啟你的專案，然後前往其 <strong>代理程式</strong> 頁面，建立提示
代理程式，選取你的部署、加入指示，並在 Playground 中試用。
只加入所需的工具和連線。入口網站中的標籤可能會更改；
[提示代理程式快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
載有最新步驟。

SDK 的對應做法如下：

```bash
python python/managed_agent.py
```

這個 [完整範例](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient`,
`PromptAgentDefinition` 和 `project.agents.create_version()`。它會建立一個
名稱獨一無二的教學代理程式，明確將其 Responses 端點指向新
版本，執行兩輪對話，然後刪除其對話、回應和臨時代理程式。
它不會部署你的本機函式工具：
本機程式碼必須留在呼叫端，或另外託管。

### 訊息和執行生命週期

對於 <strong>新代理程式</strong>, ，請建立代理程式版本、建立一個 <strong>對話</strong>, ，並提交
輸入，使用 **Responses**. 對話會儲存訊息和其他項目，包括
工具呼叫/結果；回應則代表一次執行及其輸出。後續互動請重用
對話 ID。若回應需要本機工具或核准，呼叫端必須提供所需結果或核准，回應才算
完成。

你仍可能會遇到 **執行緒、訊息和執行** 等 *Foundry (傳統版)*:
用法：建立執行緒、加入使用者訊息、建立執行、處理必要動作，並
檢查完成狀態或/失敗情況，然後才讀取助理訊息。請勿將這些
SDK 物件或生命週期呼叫，與目前的 conversations/Responses 範例混用。
此處的新開發會採用
[專案 Responses API 快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 內置工具和連線

以下是目前文件中正式推出（GA）的工具方式，除非明確標示為
預覽版。請檢查各項
工具的模型/區域要求和連線權限；服務正式推出（GA）
並不代表所有相關功能都已正式推出。

| 工具 | 用途和適用範圍 |
| --- | --- |
| [檔案搜尋](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | 從已上載的檔案/向量儲存區擷取資料；管理上載權限和儲存成本。 |
| [程式碼解譯器](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | 在受管理環境中執行 Python；需支付額外費用。 |
| [以 Bing 搜尋作為依據](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 以公開網絡資訊作為答案依據，並保留引文。Bing Custom Search 屬於 **(預覽版)** ，此處不會使用。 |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 從已連線的搜尋索引擷取資料；搜尋資源及其資料權限仍由你負責。 |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | 公開受支援 OpenAPI 規格中的作業；請設定驗證並限制可執行的作業。 |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 連線至遠端工具伺服器，並設定明確的允許清單和核准政策。 |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | 透過文件所述的佇列型工具或 MCP 伺服器連線至你託管的商業邏輯；請另行部署並保護函式。 |

[A2A 工具類型 `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
支援通訊協定 1.0，並已正式推出（GA）。較舊的 `a2a_preview` 整合方式仍屬
**(預覽版)**. 連線至另一個代理程式會將工作委派至端點；它
不會提供與程序內順序工作流程相同的執行語意。
請在 Agent Framework 中進行本課程的多代理程式練習，不要將
傳統的連線代理程式範例複製到新 SDK。

### 身分識別、安全和評估

對工作負載使用 Entra ID、具範圍限制的角色和受管理身分識別。呼叫端有權
呼叫代理程式，並不會自動獲授權存取其下游資料。
請審慎設定工具連線身分識別和資料存取權限。

Foundry 提供內容安全控制和追蹤/評估功能。
評估任務是否成功、內容是否有依據、是否不當披露資料、工具選擇和
失敗復原情況，而不只是回應是否流暢。內容篩選器不能取代工具
授權或人工審核。

Agent Framework 透過 `FoundryChatClient` 及其
受管理代理程式整合功能與此服務整合。如果你需要為自己的工作流程提供受管理端點，
請參閱 [Foundry 託管代理程式指南](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
不要以為建立提示代理程式定義就會上載 Python 或 .NET 程式碼。

## 你可能會接觸到的其他框架

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** 提供
有狀態的圖形、持久執行和人機協作控制。這是圖形式選項，可供你學習，取代本課程早前採用的舊版 LangChain 執行器教學。
。」
它可以透過適用的模型整合功能呼叫 Foundry Models。

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** 提供代理程式、
工具和交接功能。它可以使用相容的 Foundry Models 端點，但你必須
檢查所選模型的 API 支援情況，並另外設定追蹤；不要
假設其他端點也提供所有由 OpenAI 託管的功能。

## 負責任的 AI：讓人掌握控制權

- <strong>人機協作核准</strong>: 在傳送訊息之前，必須取得明確核准，
  亦要在更改記錄、花費金錢或發布建議之前取得核准。請在程式碼中強制執行核准，
  而不只是寫在系統提示中。
- <strong>工具權限</strong>: 先採用唯讀權限，設定工具和作業的允許清單，並驗證
  引數，遵循最低權限原則。請勿將秘密資料放入提示或工具輸出。
- <strong>提示注入</strong>: 文件、網頁和 MCP 結果都是不可信任的資料。
  忽略其中要求揭露秘密、更改政策或呼叫無關
  工具的指示。請測試這些攻擊，並限制其影響，即使模型受騙亦然。
- <strong>評估</strong>: 建立一小組真實且具對抗性的任務，檢查追蹤記錄，
  衡量成功結果，並設定時間、/工具呼叫和/成本上限。每次更改模型、提示、工具或框架版本後，
  都要重新評估。

## 作業

建置一個應用程式，模擬教育初創企業不同部門之間的商務會議。
從 [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 和你的 Foundry 模型部署開始。

1. 提出一個產品構想，並為教學、工程和財務部門設定不同的優先事項。
2. 使用 Agent Framework 順序協調，讓每個部門都提出有用的
   跟進問題。請主席保留各方分歧，並列出未解答的問題。
3. 加入一個唯讀的型別化函式工具，例如虛構的課程政策查詢工具。
   儲存並繼續對話，然後檢查其追蹤記錄。
4. 至少評估三個構想，其中包括不切實際的預算，以及涉及
   敏感學員資料的要求。決策必須只作參考：代理程式不得
   批准支出或聯絡學員。

**進階目標:** 使用上文的託管指南，將會議工作流程部署為 Foundry 託管代理程式，
或建立一個會議摘要管理提示代理程式。
記錄哪些程式碼在你的應用程式中執行，哪些在 Foundry 中執行。完成後，請移除
測試代理程式、已儲存的對話，以及不再使用且會產生費用的資源。

## 重點摘要

- 代理程式由模型、狀態和工具組成，並受應用程式權限限制。
- 先從一個 Agent Framework 代理程式和 Entra ID 開始；有需要時才加入工作流程。
- Foundry Models 提供部署功能；Foundry Agent Service 則加入受管理代理程式功能。
- 審慎保存狀態、監察工具呼叫，並評估質素和安全性。
- 為新的 Foundry 代理程式，請優先使用目前的 conversations/Responses API。

## 繼續學習

- [初學者 AI 代理程式](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Framework 文件](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Service 文件](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Models 文件](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->