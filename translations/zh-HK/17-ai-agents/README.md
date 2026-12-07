[![AI agents 課堂影片 (於 2026 年 12 月本次更新前錄製)](../../../translated_images/zh-HK/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# 建構 AI agents

## 簡介

AI agents 結合語言模型、工具和對話狀態。它不只會
建議下一步怎樣做，還可以選擇可用工具、檢視工具結果，並
決定接下來怎樣做。你作為開發人員，決定它可以執行哪些動作。

本課程介紹 Microsoft 平台上三個互相補足的構建模組：

- **Microsoft Agent Framework**: 以 Python 或 .NET 編寫和協調 agents。
- **Foundry Agent Service**: 使用受管理服務來管理 agent 定義、對話和工具。
- **Microsoft Foundry Models**: 尋找並部署 agents 呼叫的模型。

原始影片介紹的是較早期的框架。請按照以下範例，了解
目前的實作方式。產品和套件資料已於 **2026 年 12 月 4 日**.

## 學習目標

完成本課程後，你將能夠：

- 解釋 **LLM + 狀態 + 工具** 這個 agent 定義。
- 使用具型別的函式工具和 Microsoft Entra ID 驗證，建構 Agent Framework agent。
- 保留對話狀態並協調多個 agents。
- 選擇自行執行 agent 應用程式，還是使用 Foundry Agent Service。
- 評估 agent 的行為，並以權限和人工核准保護工具。

## 甚麼是 AI agents？

**AI agents 讓大型語言模型 (LLMs) 能夠執行任務，方法是讓它們存取
狀態和工具.**

![Agent 結合語言模型、對話狀態和工具，以執行使用者的要求。](../../../translated_images/zh-HK/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

<strong>大型語言模型</strong> - 模型會理解要求，並提出下一步行動。
Foundry 目錄中的範例包括 `gpt-5-mini` (版本 `2025-08-07`),
`gpt-5.4-mini` (版本 `2026-03-17`) 和 `Llama-3.3-70B-Instruct`。這些模型已
正式推出 (GA) ，詳見已核實的
[模型生命週期表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA 不代表模型在所有區域均可用，或與所有工具相容。本課程
使用課程預設模型， `gpt-5-mini`並以你選擇的名稱部署。

<strong>狀態</strong> - 對話記錄、工具結果和應用程式資料會為
下一輪提供背景資訊。狀態不等同模型訓練，而且不會
在程序重新啟動後自動保留。

<strong>工具</strong> - 函式、搜尋服務、API 或其他 agents 可執行特定任務。
模型會要求呼叫工具；你的應用程式或服務會執行該工具。
向模型提供工具，不代表授予它繞過應用程式存取控制的權限。

## 何時使用 agents

如果任務的下一步取決於過程中發現的資訊，agents 就很有用。
教育助理可以檢索課程指引、檢查課堂先修要求，並
向學員提出澄清問題。支援 agent 可以診斷問題並草擬
工單，交由人員核准。

固定計算或可預測的流程應使用一般程式碼。如果只需要根據文件提供答案，
則可使用檢索和單次模型呼叫。多個 agents
會增加延遲、成本和故障模式：先從一個開始，有明確理由才增加。

| 你的需求 | 合適的起點 | 由你負責運作的項目 |
| --- | --- | --- |
| 自訂 Python//.NET 邏輯、明確工作流程和本機工具 | Microsoft Agent Framework | 你的應用程式、代管環境、狀態儲存和遙測 |
| 受管理的 agent 定義、服務端工具和對話 | Foundry Agent Service | Agent 設定、存取權、評估和已連線資源；Foundry 負責運作 agent 服務 |
| 現有的圖形式應用程式或其他生態系統 | 其他框架，例如 LangGraph | 你的應用程式和框架整合；Foundry 仍可提供模型 |

這些選項並非互斥。Agent Framework 可呼叫 Foundry Agent Service，
而 Agent Framework 程式碼亦可封裝成 Foundry 代管 agent。

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
提供 Microsoft、OpenAI 和其他供應商的模型目錄。請查看
模型資訊卡，了解其授權、生命週期、支援的 API、工具呼叫、區域和價格。
不要假設只要更改模型名稱，agent 的行為就會維持不變。

### 部署模型並進行驗證

1. 按照 [課程供應商設定指引](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   和 [Foundry 資源快速入門指南](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   在你的 Azure 訂用帳戶中建立 Foundry 資源和專案。
2. 在 [Foundry 目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   中選擇 `gpt-5-mini` 並使用可用的 **Global Standard** 部署來部署模型。
   記下 <strong>部署名稱</strong>, 而不只是目錄中的模型 ID。
3. 從專案的歡迎 <strong>概覽頁面</strong> 複製/專案端點。其格式如下
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. 請向管理員索取 **Foundry User** 角色 (（前稱 **Azure AI User**) ），並在適當的 Foundry 範圍指派
   該角色，才能呼叫模型和 agents。建立資源或部署需要額外
   權限；請參閱 [快速入門的先決條件](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. 安裝 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   後執行 `az login`，並選取預期使用的訂用帳戶 `az account set --subscription <subscription-id>`.
   範例會在本機使用 `AzureCliCredential` 。在 Azure 中，請優先使用經審慎
   設定的受控識別，而不是開發人員的 CLI 工作階段。

> [!IMPORTANT]
> Foundry 讓你可以輕鬆探索模型， <strong>但不保證推論免費</strong>.
> 執行範例前，請檢查試用資格、訂用帳戶收費、模型和工具費用，以及配額。
> 請設定預算，並移除不再需要的資源。

### 了解部署選項

**無伺服器 API** 表示推論基礎結構由 Microsoft 運作。在這個
選項中， **Standard** 部署按 token 收費，而 **Provisioned** 部署則
預留輸送量容量。Global、Data Zone 和以地理區域為基礎的選項會影響
推論的處理地點。本練習通常不需要 Provisioned 容量。
受管理計算是另一個選項，適用於需要專用計算資源的模型。
請參閱 [部署類型比較](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, 版本 `2025-11-18`已正式推出，並會在支援的底層模型中作出選擇。
它不能取代工具相容性檢查或結果評估。
本課程請使用指定部署，令比較結果更容易理解。

> [!NOTE]
> **之前用過 GitHub Models？以下說明如何轉換.** 該服務已於
> **2026 年 7 月 30 日**, 終止，包括其推論 API。請建立 Foundry 專案、部署
> 模型、更換端點，並以 Entra ID 驗證取代舊有的模型存取 token。
> 請從環境中移除舊有的模型存取密碼。
> 請參閱 [官方遷移指南](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

以下是遷移方式的比較， <strong>並非可執行的舊版範例</strong>:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

完整的 [模型存取範例](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) 會載入 `.env`、進行驗證、
呼叫已部署的模型，並關閉用戶端。專案端點和資源端點並不相同：
不要自行猜測，將專案路徑附加到資源端點。

**API 金鑰替代方式:** 現有課程範例使用資源的 `/openai/v1/`
端點時，可能會將來自 `AZURE_INFERENCE_CREDENTIAL` 的金鑰傳入 OpenAI 用戶端。
本課程不會預設使用這種方式。不要將金鑰當作 Entra 認證傳入，亦不要假設
資源金鑰能授予存取專案 agent 管理 API 的權限。

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
是 Microsoft 的開源框架，可在 Python 和
.NET 中建構 agents 和多 agent 工作流程。這是本課程建議的 Microsoft 程式碼優先起點。
框架會在你的應用程式中執行；選用它不代表會自動代管你的
程式碼或保存你的狀態。

### 設定本課程

請使用 **Python 3.11+**. 。部分 Foundry SDK 雖支援 Python 3.10，但目前的
Agent Framework 套件需要 3.11 或更新版本。這些課程專用相依套件
不會改變課程其他部分所需的 Python 版本。

在 `17-ai-agents`中，按照
[本機設定指示](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)建立並啟用虛擬環境，然後執行：

```bash
python -m pip install -r python/requirements.txt
```

複製 [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 至 `.env` <strong>本課程目錄中的</strong>, ，然後設定
`FOUNDRY_PROJECT_ENDPOINT` 和 `FOUNDRY_MODEL` 為你的專案端點和部署
名稱。無需模型 API 金鑰。Python 指令碼會載入這個確切檔案，且
不會覆寫現有的環境變數。

範例會固定使用 `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` 和
`python-dotenv==1.2.4`。升級前請查看
[PyPI 套件](https://pypi.org/project/agent-framework-foundry/1.16.2/)
和 [上游存放庫](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
，因為套件版本未必完全一致。

### 具型別函式工具的單一 agent

執行完整的 [Python 範例](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

中的 `get_course_policy(topic: str) -> str` 函式會傳回簡短且清楚標示為虛構的教育政策。
裝飾器、參數註解和文件字串 `@tool` 會向模型描述該工具。
會使用 `FoundryChatClient` 連線至你的專案。
`AzureCliCredential`; `Agent` 會處理工具呼叫循環。

這是一個內容固定、唯讀的工具，並非即時的學校政策服務。
在實際應用程式中，請驗證工具引數，並在工具內獨立於模型指示，
強制執行已登入使用者的權限。

如需對應的 .NET 範例，請安裝 **.NET 8 SDK 或更新版本**, ，然後在
`17-ai-agents`中執行：

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` 和 `DefaultAzureCredential`，並載入相同的課程 `.env`.
的 [專案檔](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 固定使用 `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 和 `dotenv.net` 4.2.0.
的 [NuGet 套件](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
會引入 Agent Framework 核心相依套件。

### Threads、工作階段和持續性

較舊的教學會將對話容器稱為 *thread*. 在目前的 Agent
Framework API 中，它是 **AgentSession**. 。請在多輪對話中重用同一工作階段；否則，
後續訊息可能沒有上下文。

Python 範例會使用 `agent.create_session()`建立工作階段並進行兩輪對話，
使用 `session.to_dict()` 將其序列化，再使用 `AgentSession.from_dict()`.
還原。再次執行即可繼續使用已儲存的工作階段。對應的 .NET 範例會使用
`CreateSessionAsync()`建立工作階段、使用 `SerializeSessionAsync()` 將其序列化，再使用
`DeserializeSessionAsync()`.

還原。 `.state` 範例會將狀態儲存至課程中已忽略的
目錄。這是教學上的 **方便做法，**. 並非多使用者的持續性設計。請保護並加密
正式環境中的儲存資料、設定保留期限，並在繼續/對話前，確認使用者
所屬租用戶。本機工作階段可能會參照伺服器端的對話記錄；儲存
該參照並不等同於獨立備份服務中的資料。
請參閱 [工作階段儲存指引](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP 和代管工具

這個 [選用工具範例](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) 展示兩種不同的選擇：

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

<strong>程式碼解譯器</strong> 會在服務管理的環境中執行 Python，而非在你的
手提電腦上執行。它可以計算統計數據或製作圖表，並會產生獨立的工具費用。
範例使用 `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** 透過標準介面提供工具。
`FoundryChatClient.get_mcp_tool()` 會指示 Foundry 呼叫遠端 MCP 伺服器。
範例只允許使用 `microsoft_docs_search` Microsoft Learn 公用伺服器上的工具
，並明確允許自動執行這項唯讀搜尋。它不會
授予存取任意工具或私人資料的權限。遠端 MCP 伺服器仍需要有人負責
運作；代管的 <em>工具執行</em> 並不代表 Foundry 會代管所有
第三方 MCP 伺服器。

如要使用會產生副作用的工具，請先取得核准，並在執行前
實作核准流程。切勿對不受信任的 MCP 伺服器一概自動核准。
請參閱 [代管 MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### 多 agent 工作流程

目前的 Python 協調建構工具包括 `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` 和 `GroupChatBuilder` 。 `agent_framework.orchestrations`.
循序處理會沿着流程傳遞上下文；並行處理會分派工作；
交接會轉移控制權；群組聊天則會協調共同討論。
請先參閱 [順序工作流程教學](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
，然後再加入更複雜的模式。

完整的 [商務會議範例](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 採用順序
工作流程：先由教學主管發言，再到工程主管，最後是主席。每位參與者都能看到
先前的討論，而主席會總結尚未解決的問題，而非
假裝某項商業決策已獲批准。

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry 可觀察性

Python 代理程式及工作流程會呼叫 `configure_otel_providers()`。如要在
本機檢查追蹤記錄，請在本課的 `ENABLE_CONSOLE_EXPORTERS=true` 中設定 `.env`。如使用收集器，
請設定 `OTEL_EXPORTER_OTLP_ENDPOINT` 及適當的匯出器驗證。
請保持停用敏感內容擷取功能：提示、學習者資料及工具結果
可能包含個人資料。

將 Application Insights 連接至 Foundry 專案 <strong>不會</strong> 自動為你的
本機應用程式加入監測。請設定應用程式的匯出器來傳送其
追蹤記錄，並使用 Foundry 追蹤/評估功能來檢查工具選擇、失敗、延遲、
成本及答案品質。請參閱 [Python 和 .NET 可觀察性指南](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
是用於建置、部署和營運代理程式的受管理平台。 **提示
代理程式** 會將附有版本的定義 (模型、指示及工具) 儲存在 Foundry 中。
而 <strong>託管代理程式</strong> 會將你自己的程式碼打包，在 Foundry 管理的基礎設施上執行。
至於 <strong>暫時性代理程式</strong>, ，例如我們的 Agent Framework 範例，會將其定義保留
在你的應用程式中，同時呼叫 Foundry 專案的 Responses API。

當模型、指示和受管理工具已足夠時，
可選擇受管理的提示代理程式。若需要自訂應用程式
邏輯、本機工具或控制託管方式，則可選擇自行執行 Agent Framework 程序。這些方式可以共用模型和
服務端工具；它們並非互相競爭的 SDK。

### 在專案中建立代理程式

在 Foundry 入口網站中，開啟你的專案及其 **Agents** 頁面，建立提示
代理程式，選取部署，加入指示，然後在 playground 中試用。
只加入所需的工具和連線。入口網站標籤可能會變更；
[提示代理程式快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
載有最新步驟。

如要使用 SDK 實現相同功能：

```bash
python python/managed_agent.py
```

這個 [完整範例](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient`,
`PromptAgentDefinition` 及 `project.agents.create_version()`。它會建立一個
具有獨特名稱的教學代理程式，明確將其 Responses 端點路由至新
版本，執行兩輪對話，然後刪除其對話、回應及暫時
代理程式。它不會部署你的本機函式工具：
本機程式碼必須保留在呼叫端，或另行託管。

### 訊息與執行生命週期

對於 <strong>新代理程式</strong>, ，請建立代理程式版本，建立 <strong>對話</strong>, ，並使用
以下方式提交輸入： **Responses**. 對話會儲存訊息及其他項目，包括
工具呼叫/結果；回應則代表一次執行及其輸出。後續對話可重用
對話 ID。需要本機工具或批准的回應，只有在呼叫端提供所要求的結果或批准後，
才算完成。

你仍可能在 **執行緒、訊息和執行** 這些概念中遇到 *Foundry (傳統版)*:
：建立執行緒、加入使用者訊息、建立執行、處理必要動作，並
檢查完成/失敗狀態，然後才讀取助理訊息。不要將這些
SDK 物件或生命週期呼叫與目前的對話/Responses 範例混用。
此處的新開發採用
[專案 Responses API 快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 內建工具及連線

以下是目前文件中已正式推出（GA）的工具方案，明確
標示為預覽版的除外。請檢查每個
工具的模型/地區要求及連線權限；服務已正式推出
並不代表所有相關功能均已正式推出。

| 工具 | 用途及可用性範圍 |
| --- | --- |
| [檔案搜尋](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | 從已上載的檔案/向量儲存中擷取資料；管理上載權限及儲存成本。 |
| [程式碼解譯器](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | 在受管理環境中執行 Python；會產生額外費用。 |
| [以 Bing Search 作為依據](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 以公開網頁資訊作為答案依據，並保留引用來源。Bing Custom Search 屬 **(預覽版)** ，此處不會使用。 |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 從已連接的搜尋索引擷取資料；搜尋資源及其資料權限仍由你負責。 |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | 公開受支援的 OpenAPI 規格中的操作；設定驗證並限制操作。 |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 使用明確的允許清單及批准政策連接遠端工具伺服器。 |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | 透過文件所述的佇列式工具或 MCP 伺服器連接託管的業務邏輯；另行部署及保護函式。 |

[A2A 工具類型 `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
支援通訊協定 1.0，且已正式推出。較舊的 `a2a_preview` 整合仍屬
**(預覽版)**. 連接另一個代理程式會透過端點委派工作；它
並不提供與程序內順序工作流程相同的執行語義。
請在 Agent Framework 中保留本課的多代理程式練習，而不要將
傳統版的連接代理程式範例複製到新 SDK。

### 身分、安全性及評估

為工作負載使用 Entra ID、範圍受限的角色及受管理身分。呼叫端有權
叫用代理程式，並不代表自動獲准存取其下游資料。
請審慎設定工具連線身分及資料存取權限。

Foundry 提供內容安全控制及追蹤/評估功能。
除了回應是否流暢，亦應評估任務是否成功、答案是否有根據、是否不當披露資料、工具選擇及
失敗復原能力。內容篩選器不能取代工具
授權或人工審核。

Agent Framework 透過 `FoundryChatClient` 及其
受管理代理程式整合與此服務整合。如需為自己的工作流程提供受管理端點，
請參閱 [Foundry 託管代理程式指南](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
；不要假設建立提示代理程式定義會上載 Python 或 .NET 程式碼。

## 你可能遇到的其他框架

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** 提供
有狀態圖、持久執行及人類介入控制。這是以圖為基礎的
學習選項，可取代本課以往的舊版 LangChain 執行器教學。
它可透過適當的模型整合呼叫 Foundry Models。

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** 提供代理程式、
工具及移交功能。它可使用相容的 Foundry Models 端點，但你必須
檢查所選模型的 API 支援情況，並另行設定追蹤，而非
假設其他端點具備所有 OpenAI 託管的功能。

## 負責任的 AI：讓人保持控制

- <strong>人類介入批准</strong>: 在傳送訊息、
  更改記錄、花費金錢或發布建議之前，要求明確批准。請在程式碼中強制執行批准機制，
  而不只是依靠系統提示。
- <strong>工具權限</strong>: 先以唯讀方式開始，為工具及操作設定允許清單、驗證
  參數，並套用最低權限原則。不要在提示及工具輸出中放入機密。
- <strong>提示注入</strong>: 文件、網頁及 MCP 結果都是不可信的資料。
  忽略其中要求披露機密、更改政策或呼叫不相關
  工具的指示。測試這些攻擊，並限制模型受騙時可能造成的影響。
- <strong>評估</strong>: 建立一小組真實及對抗性任務，檢查追蹤記錄，
  衡量成功結果，並設定時間/工具呼叫/成本限制。在更改
  模型、提示、工具或框架版本後重新評估。

## 作業

建置一個應用程式，模擬一間教育初創公司各部門之間的
商務會議。從 [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 及你的 Foundry 模型部署開始。

1. 提出一個產品構想，並為教學、工程及財務部門設定各自不同的優先事項。
2. 使用 Agent Framework 順序協調，讓每個部門提出有用的
   後續問題。讓主席保留各方分歧，並列出未獲解答的問題。
3. 加入唯讀的具型別函式工具，例如虛構課程政策查詢工具。
   儲存及恢復對話，並檢查其追蹤記錄。
4. 評估至少三個提案，包括一個預算不切實際的提案，以及一個
   涉及敏感學習者資料的請求。決策僅供參考：代理程式不得
   批准開支或聯絡學習者。

**延伸目標:** 使用上述託管指南將會議工作流程部署為 Foundry 託管代理程式，
或建立受管理的提示代理程式來總結會議。
記錄哪些程式碼在你的應用程式中執行，哪些在 Foundry 中執行。完成後，
刪除測試代理程式、已儲存的對話及未使用的收費資源。

## 重點摘要

- 代理程式由模型、狀態及工具組成，並受應用程式的權限限制。
- 先從單一 Agent Framework 代理程式及 Entra ID 開始；只在有需要時引入工作流程。
- Foundry Models 提供模型部署；Foundry Agent Service 則增加受管理代理程式功能。
- 審慎持續保存狀態、觀察工具呼叫，並評估品質及安全性。
- 新的 Foundry 代理程式應優先使用目前的對話/Responses API。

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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->