[![AI 代理程式課程影片 (錄製於 2026 年 12 月此次更新之前)](../../../translated_images/zh-TW/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# 建置 AI 代理程式

## 簡介

AI 代理程式結合了語言模型、工具和對話狀態。代理程式不只是
建議該做什麼，還能選擇可用的工具、檢視其結果，並
決定下一步。身為開發人員，您可決定它能採取哪些動作。

本課程涵蓋 Microsoft 平台上三個互補的建構元件：

- **Microsoft Agent Framework**: 使用 Python 或 .NET 撰寫及協調代理程式。
- **Foundry Agent Service**: 使用受控服務管理代理程式定義、對話和工具。
- **Microsoft Foundry Models**: 探索並部署代理程式呼叫的模型。

原始影片介紹的是較早期的框架。請依照下列範例
實作目前的版本。產品與套件資訊的查核日期為 **2026 年 12 月 4 日**.

## 學習目標

完成本課程後，您將能夠：

- 說明代理程式的 **LLM + 狀態 + 工具** 定義。
- 建置具有型別化函式工具及 Microsoft Entra ID 驗證的 Agent Framework 代理程式。
- 保留對話狀態並協調多個代理程式。
- 選擇自行執行代理程式應用程式或使用 Foundry Agent Service。
- 評估代理程式行為，並透過權限和人工核准保護工具。

## 什麼是 AI 代理程式？

**AI 代理程式讓大型語言模型 (LLM) 存取狀態和工具，
以便執行任務.**

![代理程式結合語言模型、對話狀態和工具，回應使用者的請求。](../../../translated_images/zh-TW/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

<strong>大型語言模型</strong> — 模型解讀請求並提出下一步動作。
Foundry 目錄中的範例包括 `gpt-5-mini` (版本 `2025-08-07`),
`gpt-5.4-mini` (版本 `2026-03-17`) 和 `Llama-3.3-70B-Instruct`。根據查核過的
模型生命週期表，這些模型均已正式推出 (GA) ：
[模型生命週期表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA 不代表在所有區域都可使用，也不代表與所有工具相容。本課程
使用課程預設的 `gpt-5-mini`，並以您選擇的名稱部署。

<strong>狀態</strong> — 對話歷程、工具結果和應用程式資料會為
下一輪對話提供內容脈絡。狀態不同於模型訓練，且
不會在程序重新啟動後自動保留。

<strong>工具</strong> — 函式、搜尋服務、API 或其他代理程式會執行特定任務。
模型會要求呼叫工具；您的應用程式或服務則會執行呼叫。
為模型提供工具，不代表允許它繞過應用程式的存取控制。

## 何時使用代理程式

當下一步取決於任務執行過程中發現的資訊時，代理程式便很有用。
教育助理可能會擷取課程指引、檢查課程先修條件，並
向學習者提出釐清問題。支援代理程式可能會診斷問題並草擬
工單，供人員核准。

固定的計算或可預測的流程應使用一般程式碼。若只需要根據文件
提供答案，則可使用檢索搭配單次模型呼叫。多個代理程式
會增加延遲、成本和失敗情況：先從一個開始，只在有明確理由時才增加。

| 您的需求 | 合適的起點 | 由您負責的項目 |
| --- | --- | --- |
| 自訂 Python/.NET 邏輯、明確的工作流程及本機工具 | Microsoft Agent Framework | 您的應用程式、裝載、狀態儲存和遙測 |
| 受控的代理程式定義、服務端工具和對話 | Foundry Agent Service | 代理程式設定、存取權、評估和連線資源；Foundry 負責營運代理程式服務 |
| 現有的圖形式應用程式或其他生態系統 | 其他框架，例如 LangGraph | 您的應用程式和框架整合；Foundry 仍可提供模型 |

這些選項並非互斥。Agent Framework 可以呼叫 Foundry Agent Service，
Agent Framework 程式碼也可封裝為 Foundry 託管代理程式。

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
提供 Microsoft、OpenAI 和其他供應商的模型目錄。請檢查
模型卡中的授權、生命週期、支援的 API、工具呼叫、區域和定價。
不要假設更換模型名稱後，代理程式的行為仍會保持不變。

### 部署模型並進行驗證

1. 依照 [課程供應商設定指南](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   和 [Foundry 資源快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   在您的 Azure 訂用帳戶中建立 Foundry 資源和專案。
2. 在 [Foundry 目錄中](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   選擇 `gpt-5-mini` ，並使用可用的 **Global Standard** 部署類型進行部署。
   記下 <strong>部署名稱</strong>, 而不只是目錄中的模型 ID。
3. 從專案的歡迎 <strong>專案端點</strong> 頁面/概觀頁面複製。其格式如下
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. 請管理員在適當的 Foundry 範圍授予您 **Foundry User** 角色 (先前稱為 **Azure AI User**) ，以呼叫模型和代理程式。
   建立資源或部署需要額外權限；請參閱
   相關說明： [快速入門先決條件](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. 安裝 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   執行 `az login`，並使用下列命令選取所需的訂用帳戶： `az account set --subscription <subscription-id>`.
   範例在本機使用 `AzureCliCredential` 。在 Azure 中，建議使用刻意
   設定的受控識別，而非開發人員的 CLI 工作階段。

> [!IMPORTANT]
> Foundry 讓探索模型更加便利， <strong>但不保證推論免費</strong>.
> 執行範例前，請確認試用資格、訂用帳戶計費、模型和工具費用以及配額。
> 設定預算，並移除不再需要的資源。

### 了解部署選項

**Serverless API** 表示 Microsoft 負責營運推論基礎結構。在此
選項中， **Standard** 部署按權杖計費，而 **Provisioned** 部署
會保留輸送量容量。Global、Data Zone 和地理區域選項會影響
推論的處理位置。本練習通常不需要佈建容量。
Managed compute 是需要專用運算資源的模型可使用的另一個選項。
請參閱 [部署類型比較](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, 版本 `2025-11-18`，已正式推出，並會從支援的底層
模型中進行選擇。它不能取代工具相容性檢查或結果評估。
本課程請使用特定部署，以便更容易解讀比較結果。

> [!NOTE]
> **先前使用過 GitHub Models？以下說明如何轉換.** 該服務已於
> **2026 年 7 月 30 日**, 終止，包括其推論 API。請建立 Foundry 專案、部署
> 模型、更換端點，並以 Entra ID 驗證取代舊的模型存取權杖。
> 從您的環境中移除舊的模型存取密碼。
> 請參閱 [官方移轉指南](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

以下是移轉比較， <strong>不是可執行的舊版範例</strong>:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

完整的 [模型存取範例](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) 會載入 `.env`、進行驗證、
呼叫已部署的模型並關閉用戶端。專案端點與資源
端點不同：不要憑猜測將專案路徑附加到資源端點。

**API 金鑰替代方案:** 使用資源 `/openai/v1/`
端點的現有課程範例，可能會將來自 `AZURE_INFERENCE_CREDENTIAL` 的金鑰傳給 OpenAI 用戶端。
這不是此處的預設做法。不要將金鑰當成 Entra 認證傳入，也不要假設
資源金鑰可授予專案代理程式管理 API 的存取權。

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
是 Microsoft 的開放原始碼框架，適用於 Python 和
.NET 的代理程式及多代理程式工作流程。它是本課程建議使用的 Microsoft 程式碼優先起點。
此框架在您的應用程式中執行；選擇它不會自動裝載您的
程式碼或持續保存狀態。

### 設定本課程環境

使用 **Python 3.11+**. 。雖然部分 Foundry SDK 支援 Python 3.10，但目前的
Agent Framework 套件需要 3.11 或更新版本。這些課程專用相依套件
不會改變課程其他部分的 Python 需求。

從 `17-ai-agents`開始，依照
[本機設定說明](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)建立並啟用虛擬環境，然後執行：

```bash
python -m pip install -r python/requirements.txt
```

將 [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 複製為 `.env` <strong>本課程目錄中的檔案</strong>, ，然後將
`FOUNDRY_PROJECT_ENDPOINT` 和 `FOUNDRY_MODEL` 分別設定為您的專案端點和部署
名稱。不需要模型 API 金鑰。Python 指令碼會載入這個指定的檔案，且不會
覆寫現有環境變數。

範例固定使用 `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` 和
`python-dotenv==1.2.4`的版本。升級前請查看
[PyPI 套件](https://pypi.org/project/agent-framework-foundry/1.16.2/)
和 [上游存放庫](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
：各套件版本並不完全相同。

### 具有型別化函式工具的單一代理程式

執行完整的 [Python 範例](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

其中的 `get_course_policy(topic: str) -> str` 函式會傳回一段簡短且清楚標示為
虛構的教育政策。 `@tool` 裝飾器、參數型別註記和文件字串
會向模型描述該工具。 `FoundryChatClient` 會使用下列項目連接至您的專案：
`AzureCliCredential`; `Agent` 則負責處理工具呼叫迴圈。

這是具有固定內容的唯讀工具，並非即時學校政策服務。
在實際應用程式中，請在工具內驗證工具引數，並獨立於模型指示，
強制執行已登入使用者的權限。

如需執行對應的 .NET 範例，請安裝 **.NET 8 SDK 或更新版本**, ，然後從
`17-ai-agents`執行：

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` 和 `DefaultAzureCredential`，並載入相同的課程設定檔： `.env`.
其中 [專案檔](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 固定使用 `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 和 `dotenv.net` 4.2.0.
而 [NuGet 套件](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
會帶入核心 Agent Framework 相依套件。

### 執行緒、工作階段與持續保存

較舊的教學課程將對話容器稱為 <em>執行緒</em>. 。在目前的 Agent
Framework API 中，它稱為 **AgentSession**. 。請在各輪對話中重複使用同一個工作階段；否則
後續提問可能沒有內容脈絡。

Python 範例使用下列方法建立工作階段： `agent.create_session()`，執行兩輪對話，
使用下列方法將其序列化： `session.to_dict()` ，並使用下列方法還原： `AgentSession.from_dict()`.
再次執行即可接續已儲存的工作階段。對應的 .NET 範例使用下列方法建立工作階段：
`CreateSessionAsync()`，使用下列方法將其序列化： `SerializeSessionAsync()` ，並使用下列方法還原：
`DeserializeSessionAsync()`.

範例會將狀態儲存在本課程被忽略的 `.state` 目錄下。這是
為了教學方便， <strong>並非多使用者持續保存設計</strong>. 。請保護並加密
正式環境的儲存空間、設定保留期限，並在接續對話前檢查使用者/租用戶的擁有權。
本機工作階段可能參照伺服器端的歷程；儲存
該參照並不等於獨立備份服務的資料。
請參閱 [工作階段儲存指引](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP 和託管工具

此 [選用工具範例](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) 示範兩種不同的選擇：

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** 在服務管理的環境中執行 Python，而非在您的
筆記型電腦上執行。它可以計算統計資料或產生圖表，並另有工具費用。
範例使用 `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** 透過標準介面公開工具。
`FoundryChatClient.get_mcp_tool()` 會指示 Foundry 呼叫遠端 MCP 伺服器。
範例僅允許使用 `microsoft_docs_search` ，該工具位於公開的 Microsoft Learn 伺服器上，
並明確允許自動執行這項唯讀搜尋。它不會
授予任意工具或私人資料的存取權。遠端 MCP 伺服器仍需要
有人營運：託管 <em>工具執行</em> 並不表示 Foundry 會託管每一個
第三方 MCP 伺服器。

對於有副作用的工具，請要求核准，並在執行前實作完整的
核准往返流程。切勿對不受信任的 MCP 伺服器一律自動核准。
請參閱 [託管 MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### 多代理程式工作流程

目前的 Python 協調建置器包括 `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` 和 `GroupChatBuilder` ，位於 `agent_framework.orchestrations`.
。循序處理會沿著管線傳遞內容脈絡；並行處理會分派
工作；交接會轉移控制權；群組聊天則會協調共同討論。
請先參閱 [順序式工作流程教學](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
再加入更複雜的模式之前。

完整的 [商務會議範例](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 使用順序式
工作流程：教學主管、工程主管，接著是主席。每位參與者都能看到
先前的討論，而主席會摘要尚未解決的問題，而不是
假裝商務決策已獲核准。

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry 可觀測性

Python 代理程式和工作流程會呼叫 `configure_otel_providers()`。若要檢查追蹤資料
，請在本機設定 `ENABLE_CONSOLE_EXPORTERS=true` 在課程中 `.env`。若要使用收集器，
請設定 `OTEL_EXPORTER_OTLP_ENDPOINT` 以及適當的匯出器驗證。
請勿啟用敏感內容擷取：提示、學習者資料和工具結果
可能包含個人資訊。

將 Application Insights 連線至 Foundry 專案， <strong>不會</strong> 自動為您的
本機應用程式加入檢測。請設定應用程式的匯出器，以傳送其
追蹤資料，並使用 Foundry 追蹤/評估功能檢視工具選擇、失敗、延遲、
成本與回答品質。請參閱 [Python 和 .NET 可觀測性指南](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
是用來建置、部署和操作代理程式的受控平台。一個 **提示詞
代理程式** 會儲存具版本控制的定義 (（模型、指示和工具）) 於 Foundry。
一個 <strong>託管式代理程式</strong> 會封裝您自己的程式碼，並在 Foundry 管理的基礎結構上執行。
一個 <strong>暫時性代理程式</strong>, 例如我們的 Agent Framework 範例，會將其定義保留
在您的應用程式中，同時呼叫 Foundry 專案 Responses API。

當模型、指示和受控工具
已足夠時，請選擇受控提示詞代理程式。若您需要自訂應用程式
邏輯、本機工具或主控環境控制權，請選擇自己的 Agent Framework 程序。這些途徑可以共用模型和
服務端工具；它們並非彼此競爭的 SDK。

### 在專案中建立代理程式

在 Foundry 入口網站中，開啟您的專案及其 <strong>代理程式</strong> 頁面，建立提示詞
代理程式，選取您的部署項目、加入指示，並在遊樂場中試用。
只加入所需的工具和連線。入口網站上的標籤可能會變更；
[提示詞代理程式快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
包含目前的操作步驟。

對應的 SDK 範例如下：

```bash
python python/managed_agent.py
```

此 [完整範例](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient`,
`PromptAgentDefinition` 和 `project.agents.create_version()`。它會建立一個
名稱唯一的教學用代理程式，並明確將其 Responses 端點指向新
版本，執行兩輪，之後刪除其對話、回應和暫存代理程式
。它不會部署您的本機函式工具：
本機程式碼必須保留在呼叫端，或另外託管。

### 訊息和執行生命週期

對於 **新代理程式，**, 請建立代理程式版本、建立一個 <strong>對話</strong>, 並提交
輸入，使用 **Responses**. 。對話會儲存訊息和其他項目，包括
工具呼叫/結果；回應則代表一次執行及其輸出。後續請重複使用
對話 ID。需要本機工具或核准的回應，在
呼叫端提供所要求的結果或核准之前，尚未完成。

您仍可能會遇到 **執行緒、訊息和執行** 等 *Foundry (傳統版)*:
建立執行緒、加入使用者訊息、建立執行、處理必要動作，並
檢查是否已完成或/失敗，再讀取助理訊息。請勿將這些
SDK 物件或生命週期呼叫，與目前的 conversations/Responses 範例混用。
此處的新開發應遵循
[專案 Responses API 快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 內建工具和連線

以下是目前文件中正式推出（GA）的工具途徑，除非明確
標示為預覽版。請確認各
工具的模型、/區域需求和連線權限；服務正式推出
並不代表所有相關功能都已正式推出。

| 工具 | 用途和可用性界線 |
| --- | --- |
| [檔案搜尋](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | 從已上傳的檔案中擷取資料/向量存放區；管理上傳權限和儲存成本。 |
| [程式碼解譯器](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | 在受控環境中執行 Python；需支付額外費用。 |
| [以 Bing 搜尋結果為依據](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 以公開網路資訊為答案提供依據，並保留引用。Bing Custom Search 為 **(預覽版)** ，此處不會使用。 |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 從連線的搜尋索引擷取資料；搜尋資源及其資料權限仍由您負責。 |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | 公開受支援 OpenAPI 規格中的作業；請設定驗證並限制可用作業。 |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 透過明確的允許清單和核准原則連線至遠端工具伺服器。 |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | 透過文件所述的佇列型工具或 MCP 伺服器連線至您託管的商業邏輯；請另外部署並保護函式。 |

[A2A 工具類型 `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
支援 1.0 通訊協定，且已正式推出（GA）。較舊的 `a2a_preview` 整合仍處於
**(預覽版)**. 。連線至另一個代理程式會透過端點委派工作；它
不會提供與程序內順序式工作流程相同的執行語意。
請在 Agent Framework 中進行本課程的多代理程式練習，不要將
傳統版已連線代理程式範例複製到新版 SDK。

### 身分識別、安全性和評估

針對工作負載使用 Entra ID、具範圍限制的角色和受控識別。呼叫端有權
呼叫代理程式，並不代表其自動獲准存取下游資料。
請審慎設定工具連線的身分識別和資料存取權限。

Foundry 提供內容安全控制和追蹤/評估功能。
評估任務成功率、根據事實的程度、不當資訊揭露、工具選擇和
失敗復原，而不只看回應是否流暢。內容篩選器無法取代工具
授權或人工審查。

Agent Framework 透過 `FoundryChatClient` 和其
受控代理程式整合與此服務整合。若您需要自己工作流程的受控端點，
請參閱 [Foundry 託管式代理程式指南](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
；不要以為建立提示詞代理程式定義就會上傳 Python 或 .NET 程式碼。

## 您可能會遇到的其他架構

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** 提供
有狀態的圖形、持久執行和人在迴圈中的控制機制。它是以圖形為基礎的
選項，可取代本課程先前的舊版 LangChain 執行器教學。
它可以透過適當的模型整合來呼叫 Foundry Models。

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** 提供代理程式、
工具和交接功能。它可以使用相容的 Foundry Models 端點，但您必須
確認所選模型支援的 API，並另外設定追蹤功能，而不要
假設所有由 OpenAI 託管的功能都能在其他端點上使用。

## 負責任的 AI：讓人類掌握控制權

- <strong>人在迴圈中的核准</strong>: 要求在傳送訊息、
  變更記錄、花費金錢或發布建議前，必須明確核准。請在程式碼中強制執行核准，
  而不只是寫在系統提示中。
- <strong>工具權限</strong>: 從唯讀開始，將工具和作業加入允許清單，並驗證
  引數及採用最低權限原則。請勿將祕密放入提示或工具輸出中。
- <strong>提示注入</strong>: 文件、網頁和 MCP 結果都是不受信任的資料。
  忽略其中要求揭露祕密、變更原則或呼叫不相關
  工具的指示。請測試這些攻擊，並在模型受騙時仍限制其影響。
- <strong>評估</strong>: 建立一小組真實且具對抗性的任務，檢查追蹤資料，
  衡量成功結果，並設定時間/／工具呼叫/／成本限制。變更模型、提示、工具或架構版本後，請重新評估。
  。

## 作業

建置一個應用程式，模擬教育新創公司不同部門之間的商務會議。從
開始使用 [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 和您的 Foundry 模型部署項目。

1. 提出產品構想。讓教學、工程和財務部門各有不同的優先事項。
2. 使用 Agent Framework 順序式協調流程，讓各部門提出實用的
   後續問題。請主席保留意見分歧，並列出尚未解答的問題。
3. 加入唯讀的具型別函式工具，例如虛構的課程政策查詢工具。
   儲存並接續對話，並檢查其追蹤資料。
4. 至少評估三個提案，包括不切實際的預算，以及
   涉及敏感學習者資料的請求。決策必須僅供建議參考：代理程式不得
   核准支出或聯絡學習者。

**延伸挑戰:** 使用
上方的託管指南，將會議工作流程部署為 Foundry 託管式代理程式，或建立一個用來摘要會議的受控提示詞代理程式。
記錄哪些程式碼在您的應用程式中執行，哪些在 Foundry 中執行。完成後，請移除
測試代理程式、儲存的對話和未使用且會計費的資源。

## 重點摘要

- 代理程式是結合狀態和工具的模型，並受應用程式權限限制。
- 從單一 Agent Framework 代理程式和 Entra ID 開始；只在需要時才加入工作流程。
- Foundry Models 提供部署項目；Foundry Agent Service 則增加受控代理程式功能。
- 審慎保存狀態、監控工具呼叫，並評估品質和安全性。
- 新的 Foundry 代理程式應優先使用目前的 conversations/Responses API。

## 繼續學習

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->