[![AI agents 課堂影片 (於 2026 年 12 月本次更新前錄製)](../../../translated_images/zh-MO/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# 建構 AI agents

## 簡介

AI agents 將語言模型與工具及對話狀態結合。它們不會只
建議應採取的行動，還可以選擇可用的工具、檢視其結果，並
決定下一步應採取甚麼行動。你作為開發人員，決定它可以採取哪些行動。

本課程介紹 Microsoft 平台上的三個互補組件：

- **Microsoft Agent Framework**: 以 Python 或 .NET 編寫及協調 agents。
- **Foundry Agent Service**: 使用受管理服務管理 agent 定義、對話及工具。
- **Microsoft Foundry Models**: 探索及部署 agents 所呼叫的模型。

原影片介紹的是較早期的框架。請參考以下範例，了解
目前的實作方式。產品及套件資訊已於 **2026 年 12 月 4 日**.

## 學習目標

完成本課程後，你將能夠：

- 說明 **LLM + 狀態 + 工具** 這個 agent 定義。
- 使用具型別的函式工具及 Microsoft Entra ID 驗證，建構 Agent Framework agent。
- 保留對話狀態並協調多個 agents。
- 選擇自行執行 agent 應用程式，還是使用 Foundry Agent Service。
- 評估 agent 行為，並透過權限及人工審批保護工具。

## 甚麼是 AI agents？

**AI agents 讓大型語言模型 (LLM) 能夠透過存取
狀態及工具來執行任務.**

![Agent 將語言模型、對話狀態及工具結合，以回應使用者的要求。](../../../translated_images/zh-MO/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

<strong>大型語言模型</strong> - 模型會解讀要求，並提出下一步行動。
Foundry 目錄中的範例包括 `gpt-5-mini` (版本 `2025-08-07`),
`gpt-5.4-mini` (版本 `2026-03-17`) 以及 `Llama-3.3-70B-Instruct`。這些模型
已正式推出 (GA) ，詳情請參閱已查核的
[模型生命週期表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA 並不代表在所有地區均可使用，亦不代表與所有工具相容。本課程
使用課程預設模型， `gpt-5-mini`，並以你選擇的名稱部署。

<strong>狀態</strong> - 對話記錄、工具結果及應用程式資料會提供
下一輪所需的脈絡。狀態並不等同於模型訓練，而且
程序重新啟動後，狀態不會自動保留。

<strong>工具</strong> - 函式、搜尋服務、API 或其他 agents 可執行特定任務。
模型會要求呼叫工具；你的應用程式或服務則負責執行。
向模型提供工具，並不會讓它有權繞過應用程式的存取控制。

## 何時使用 agents

當任務的下一步取決於過程中發現的資訊時，agents 便很有用。
教育助理可以檢索課程指引、核對課堂先修要求，並
向學員提出澄清問題。支援 agent 可以診斷問題，並草擬
一張待人員審批的支援單。

固定計算或可預測的步驟應使用一般程式碼。若只需根據文件提供答案，則使用檢索及
單次模型呼叫即可。多個 agents 會增加延遲、成本及故障模式：先從一個 agent 開始，只有在有明確理由時才增加。
多個 agents 會增加延遲、成本及故障模式：先從一個 agent 開始，只有在有明確理由時才增加。

| 你的需求 | 合適的起點 | 由你負責管理的項目 |
| --- | --- | --- |
| 自訂 Python//.NET 邏輯、明確工作流程及本機工具 | Microsoft Agent Framework | 你的應用程式、託管環境、狀態儲存及遙測 |
| 受管理的 agent 定義、服務端工具及對話 | Foundry Agent Service | Agent 設定、存取權、評估及連線資源；Foundry 負責操作 agent 服務 |
| 現有的圖形式應用程式或其他生態系統 | 其他框架，例如 LangGraph | 你的應用程式及框架整合；Foundry 仍可提供模型 |

這些選項並非互斥。Agent Framework 可以呼叫 Foundry Agent Service，
而 Agent Framework 程式碼亦可打包為由 Foundry 託管的 agent。

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
提供 Microsoft、OpenAI 及其他供應商的模型目錄。請查看
模型卡，了解其授權、生命週期、支援的 API、工具呼叫功能、地區及價格。
不要假設更換模型名稱後，agent 行為仍會維持不變。

### 部署模型並進行驗證

1. 按照 [課程供應商設定指引](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   及 [Foundry 資源快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   在 Azure 訂用帳戶中建立 Foundry 資源及專案。
2. 在 [Foundry 目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   中選擇 `gpt-5-mini` ，並使用可用的 **Global Standard** 部署來部署模型。
   記下 <strong>部署名稱</strong>, ，而不只是目錄中的模型 ID。
3. 從專案的歡迎 <strong>概覽頁面</strong> 複製/專案端點。其格式如下
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. 請管理員在適當的 Foundry 範圍內，授予你 **Foundry User** 角色 (（先前稱為 **Azure AI User**) ）
   ，以便呼叫模型及 agents。建立資源或部署需要額外
   權限；請參閱 [快速入門的先決條件](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. 安裝 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   ，然後執行 `az login`，並選取預定使用的訂用帳戶 `az account set --subscription <subscription-id>`.
   範例會在本機使用 `AzureCliCredential` 。在 Azure 中，請使用經過審慎
   設定的受控識別，而非開發人員的 CLI 工作階段。

> [!IMPORTANT]
> Foundry 是探索模型的便捷方式， <strong>但不保證推論免費</strong>.
> 執行範例前，請先確認試用資格、訂用帳戶計費、模型及工具收費，以及配額。
> 設定預算，並移除不再需要的資源。

### 了解部署選項

**無伺服器 API** 表示 Microsoft 負責操作推論基礎設施。在此
選項中， **Standard** 部署按 token 收費，而 **Provisioned** 部署則
會預留輸送量容量。Global、Data Zone 及按地理位置劃分的選項會影響
推論的處理地點。本練習通常無需使用 Provisioned 容量。
受管理運算是另一個選項，適用於需要專用運算資源的模型。
請參閱 [部署類型比較](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, 版本 `2025-11-18`已正式推出（GA），並會在支援的底層模型之間作出選擇。
它不能取代工具相容性檢查或結果評估。
本課程請使用指定的部署，讓比較結果更容易理解。

> [!NOTE]
> **曾使用 GitHub Models？以下說明如何轉換.** 該服務已於
> **2026 年 7 月 30 日**, 退役，包括其推論 API。請建立 Foundry 專案、部署
> 模型、更換端點，並以 Entra ID 驗證取代舊有的模型存取權杖。
> 從環境中移除舊有的模型存取密碼。
> 請參閱 [官方遷移指南](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

以下是遷移方式比較， <strong>並非可執行的舊版範例</strong>:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

完整的 [模型存取範例](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) 會載入 `.env`、進行驗證、
呼叫已部署的模型，並關閉用戶端。專案端點與資源
端點並不相同：不要憑猜測把專案路徑加到資源端點上。

**API 金鑰替代方案:** 現有課程範例可使用資源的 `/openai/v1/`
端點，並將來自 `AZURE_INFERENCE_CREDENTIAL` 的金鑰傳遞給 OpenAI 用戶端。
本課程不以此為預設方式。不要將金鑰當作 Entra 認證傳遞，也不要假設
資源金鑰可讓你存取專案的 agent 管理 API。

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
是 Microsoft 的開源框架，可用於 Python 及 .NET 中的 agents 和多 agent 工作流程。
這是本課程建議採用的 Microsoft 程式碼優先起點。
此框架會在你的應用程式中執行；選用此框架並不會自動託管你的
程式碼或持續保存狀態。

### 設定本課程

新環境請使用 **Python 3.14.11** ； **Python 3.12** 是課程要求的最低版本。
請將本課程固定版本的 Agent Framework 套件安裝在獨立的虛擬
環境中，不要與課程根目錄的相依套件混用。

從 `17-ai-agents`建立並啟用虛擬環境，請依照
[本機設定指示](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)操作，然後執行：

```bash
python -m pip install -r python/requirements.txt
```

將 [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 複製到 `.env` <strong>本課程目錄中的</strong>, ，然後設定
`FOUNDRY_PROJECT_ENDPOINT` 及 `FOUNDRY_MODEL` 為你的專案端點及部署
名稱。無需使用模型 API 金鑰。Python 指令碼會載入此特定檔案，且不會
覆寫現有的環境變數。

範例固定使用 `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` 及
`python-dotenv==1.2.4`。升級前請查看
[PyPI 套件](https://pypi.org/project/agent-framework-foundry/1.16.2/)
及 [上游儲存庫](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
；各套件的版本並非完全相同。

### 使用具型別函式工具的單一 agent

執行完整的 [Python 範例](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

此 `get_course_policy(topic: str) -> str` 函式會傳回一份內容簡短且標示清楚的
虛構教育政策。 `@tool` 修飾器、參數註釋及文件字串
會向模型描述此工具。 `FoundryChatClient` 會使用
`AzureCliCredential`; `Agent` 連線至你的專案並處理工具呼叫流程。

這是一個內容固定的唯讀工具，並非即時學校政策服務。
在真實應用程式中，請驗證工具引數，並在工具內獨立於模型指示，
執行已登入使用者的權限檢查。

如要使用對應的 .NET 範例，請安裝 **.NET 8 SDK 或更新版本**, 然後在
`17-ai-agents`中執行：

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) 會使用 `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` 及 `DefaultAzureCredential`，並載入相同的課程 `.env`.
此 [專案檔案](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 固定使用 `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 及 `dotenv.net` 4.2.0.
此 [NuGet 套件](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
會引入 Agent Framework 核心相依套件。

### 執行緒、工作階段及持續保存

較舊的教學會將對話容器稱為 *thread*. 在目前的 Agent
Framework API 中，它是 **AgentSession**. 請在多輪對話中重複使用同一工作階段，否則
後續對話可能沒有上下文。

Python 範例會使用 `agent.create_session()`建立工作階段、進行兩輪對話，
並以 `session.to_dict()` 序列化及還原。 `AgentSession.from_dict()`.
再次執行即可繼續已儲存的工作階段。.NET 對應範例會使用
`CreateSessionAsync()`建立工作階段、以 `SerializeSessionAsync()` 序列化，並以
`DeserializeSessionAsync()`.

還原。範例會將狀態儲存在課程忽略的 `.state` 目錄中。這只是
教學上的便利做法， <strong>並非多使用者持續保存狀態的設計</strong>. 請保護並加密
正式環境的儲存資料，設定保留期限，並在/繼續對話前核實使用者的
租用戶歸屬。本機工作階段可能會參照伺服器端的歷史記錄；儲存該參照
並不代表已獨立備份服務上的資料。
請參閱 [工作階段儲存指引](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP 及託管工具

此 [可選的工具範例](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) 展示兩種不同的選項：

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** 會在服務管理的環境中執行 Python，而非在你的
手提電腦上執行。它可計算統計資料或製作圖表，並會產生獨立的工具費用。
範例使用 `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** 透過標準介面提供工具。
`FoundryChatClient.get_mcp_tool()` 會指示 Foundry 呼叫遠端 MCP 伺服器。
範例只允許使用 `microsoft_docs_search` Microsoft Learn 公開伺服器上的搜尋工具
，並明確允許自動執行這項唯讀搜尋。它不會
授予對任意工具或私人資料的存取權。遠端 MCP 伺服器仍需要有人負責
操作；託管的 <em>工具執行</em> 並不表示 Foundry 會託管所有
第三方 MCP 伺服器。

對於會產生副作用的工具，請要求審批，並在執行前實作完整的審批流程
往返。切勿對不受信任的 MCP 伺服器一概自動審批。
請參閱 [託管 MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### 多 agent 工作流程

目前的 Python 協調建構器包括 `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` 及 `GroupChatBuilder` 。 `agent_framework.orchestrations`.
循序處理會沿管道傳遞上下文；並行處理會分派工作；交接會轉移控制權；群組聊天則協調共同討論。
循序處理會沿管道傳遞上下文；並行處理會分派工作；交接會轉移控制權；群組聊天則協調共同討論。
請先參閱 [循序工作流程教學](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
再加入更複雜的模式。

完整的 [商務會議範例](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 採用循序
工作流程：教學主管、工程主管，然後是主席。每位參與者都會看到
之前的討論，而主席會總結尚未解決的問題，而非
假裝商業決策已獲批准。

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry 可觀測性

Python 代理程式和工作流程會呼叫 `configure_otel_providers()`。如要檢視追蹤
記錄，請在課程中設定 `ENABLE_CONSOLE_EXPORTERS=true` 。如要使用收集器， `.env`，
請設定 `OTEL_EXPORTER_OTLP_ENDPOINT` 及適當的匯出器驗證。
請勿啟用敏感內容擷取：提示、學員資料和工具結果
可能包含個人資料。

將 Application Insights 連線至 Foundry 專案，並不會 <strong>自動</strong> 為你的
本機應用程式加入檢測。請設定應用程式的匯出器，以傳送其
追蹤記錄，並使用 Foundry 追蹤/評估來檢視工具選擇、失敗、延遲、
成本和答案質素。請參閱 [Python 和 .NET 可觀測性指南](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
是用來建置、部署和操作代理程式的受管理平台。 **提示
代理程式** 會在 Foundry 中儲存版本化定義，當中包含 (模型、指示和工具) 。
自行託管的 <strong>代理程式</strong> 會將你自己的程式碼封裝，並在 Foundry 管理的基礎結構上執行。
而 <strong>暫時性代理程式</strong>, （例如我們的 Agent Framework 範例）會將其定義保留
在你的應用程式中，同時呼叫 Foundry 專案 Responses API。

如果模型、指示和受管理工具已足夠，請選擇受管理的提示代理程式。
如果你需要自訂應用程式邏輯、本機工具或自行控制託管方式，請選擇自己的 Agent Framework 程序。
這些方法可共用模型和服務端工具；
它們並非互相競爭的 SDK。

### 在專案中建立代理程式

在 Foundry 入口網站中，開啟你的專案及其 <strong>代理程式</strong> 頁面，建立提示
代理程式，選取你的部署、加入指示，並在遊樂場中試用。
只加入所需的工具和連線。入口網站的標籤可能會變更；
[提示代理程式快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
包含目前的步驟。

如要使用 SDK 進行同等操作：

```bash
python python/managed_agent.py
```

此 [完整範例](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) 會使用 `AIProjectClient`,
`PromptAgentDefinition` 和 `project.agents.create_version()`。它會建立一個
名稱唯一的教學代理程式，明確將其 Responses 端點路由至新
版本，執行兩輪對話，然後刪除其對話、回應和暫時代理程式。
此範例不會部署你的本機函式工具：
本機程式碼必須保留在呼叫端，或另行託管。

### 訊息與執行生命週期

對於 <strong>新代理程式</strong>, ，請建立代理程式版本、建立 <strong>對話</strong>, ，並使用
提交輸入 **Responses**. 對話會儲存訊息及其他項目，包括
工具呼叫/結果；回應則代表一次執行及其輸出。後續操作可重用
對話 ID。若回應需要本機工具或核准，呼叫端提供所要求的結果或核准之前，
該回應都尚未完成。

你仍可能會遇到 **執行緒、訊息和執行** 這些 *Foundry (傳統)*:
功能：建立執行緒、加入使用者訊息、建立執行、處理所需動作，並在讀取助理訊息前
檢查是否完成/或失敗。請勿將這些
SDK 物件或生命週期呼叫，與目前的對話/Responses 範例混用。
這裡的新開發應遵循
[專案 Responses API 快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 內建工具和連線

以下是目前文件所列的 GA 工具路徑，但明確標示為預覽版的項目除外。
請檢查各項
工具的模型/和區域需求，以及連線權限；服務已達 GA
並不代表所有相關功能都已達 GA。

| 工具 | 用途與可用性界線 |
| --- | --- |
| [檔案搜尋](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | 從已上載的檔案/向量儲存體擷取資料；請管理上載權限和儲存成本。 |
| [程式碼解譯器](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | 在受管理環境中執行 Python；須支付額外費用。 |
| [以 Bing Search 作基礎](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 以公開網絡資訊作答，並保留引文。Bing Custom Search 為 **(預覽版)** ，本課程不會使用。 |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 從已連線的搜尋索引擷取資料；搜尋資源及其資料權限仍由你負責。 |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | 公開受支援 OpenAPI 規格中的作業；請設定驗證並限制可用作業。 |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 連線至遠端工具伺服器，並明確設定允許清單和核准原則。 |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | 透過文件所述的佇列型工具或 MCP 伺服器連線至你託管的商業邏輯；請另行部署並保護函式。 |

[A2A 工具類型 `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
支援通訊協定 1.0，並已達 GA。較舊的 `a2a_preview` 整合仍屬
**(預覽版)**. 。連線至另一個代理程式會將工作委派至端點；它
不會提供與程序內循序工作流程相同的執行語義。
請在 Agent Framework 中進行本課程的多代理程式練習，不要複製
傳統的已連線代理程式範例至新 SDK。

### 身分識別、安全與評估

對工作負載使用 Entra ID、具範圍限制的角色和受控識別。呼叫端有權
呼叫代理程式，並不代表自動獲授權存取其下游資料。
請仔細設定工具連線的身分識別和資料存取權限。

Foundry 提供內容安全控制和追蹤/評估功能。
評估工作成功率、依據性、不當披露、工具選擇和
故障復原，而不只是回應是否流暢。內容篩選器不能取代工具
授權或人工審核。

Agent Framework 透過 `FoundryChatClient` 及其
受管理代理程式整合功能與此服務整合。如果你需要自行工作流程的受管理端點，
請參閱 [Foundry 託管代理程式指南](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
；不要假設建立提示代理程式定義會上載 Python 或 .NET 程式碼。

## 你可能會遇到的其他架構

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** 提供
具狀態的圖形、持久執行和人在迴圈中的控制。這是以圖形為基礎的
選項，可取代本課程舊版的 LangChain 執行器教學。
它可透過適當的模型整合呼叫 Foundry Models。

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** 提供代理程式、
工具和交接功能。它可使用相容的 Foundry Models 端點，但你必須
檢查所選模型的 API 支援情況，並另外設定追蹤，而不要
假設每項由 OpenAI 託管的功能都能在其他端點使用。

## 負責任的 AI：讓人保持掌控

- <strong>人在迴圈中的核准</strong>: 在傳送訊息、
  變更記錄、花費金錢或發布建議之前，必須先取得明確核准。請在程式碼中強制執行核准，
  而不只是寫在系統提示中。
- <strong>工具權限</strong>: 應從唯讀開始，設定工具和作業的允許清單，並驗證
  引數及套用最低權限原則。請勿將機密放入提示或工具輸出。
- <strong>提示注入</strong>: 文件、網頁和 MCP 結果均屬不可信資料。
  忽略其中要求披露機密、變更原則或呼叫無關
  工具的指示。請測試這些攻擊，並限制其影響，即使模型受騙亦然。
- <strong>評估</strong>: 建立一小組真實且具對抗性的任務，檢視追蹤記錄，
  量度成功結果，並設定時間、/工具呼叫和/成本上限。變更
  模型、提示、工具或架構版本後，請重新評估。

## 作業

建置一個應用程式，模擬教育初創企業不同部門之間的商務會議。
請從 [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 和你的 Foundry 模型部署開始。

1. 提出一個產品構想，並為教學、工程和財務部門設定不同的優先事項。
2. 使用 Agent Framework 循序協調，讓各部門提出有用的
   後續問題。請主席保留意見分歧，並列出尚未解答的問題。
3. 加入唯讀的具型別函式工具，例如虛構的課程政策查詢工具。
   儲存並繼續對話，並檢視其追蹤記錄。
4. 至少評估三個提案，其中包括不切實際的預算，以及
   涉及敏感學員資料的要求。決策必須只供參考：代理程式不得
   批准支出或聯絡學員。

**延伸目標:** 使用上述託管指南，將會議工作流程部署為 Foundry 託管代理程式，
或建立一個可總結會議的受管理提示代理程式。
請記錄哪些程式碼在你的應用程式中執行，哪些在 Foundry 中執行。完成後，請移除
測試代理程式、已儲存的對話和不再使用且會產生費用的資源。

## 重點摘要

- 代理程式由模型、狀態和工具組成，並受應用程式權限限制。
- 先從單一 Agent Framework 代理程式和 Entra ID 開始；有需要時才引入工作流程。
- Foundry Models 提供部署；Foundry Agent Service 則加入受管理代理程式功能。
- 妥善保存狀態、觀察工具呼叫，並評估質素和安全性。
- 新建 Foundry 代理程式時，應優先使用目前的對話/Responses API。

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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->