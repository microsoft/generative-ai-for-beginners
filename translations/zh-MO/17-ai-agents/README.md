[![AI agents 課程影片 (於 2026 年 12 月本次更新前錄製)](../../../translated_images/zh-MO/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# 建立 AI agents

## 簡介

AI agents 將語言模型與工具及對話狀態結合。agent 不只是
建議應該怎樣做，還可以選擇可用的工具、檢視其結果，並
決定下一步要做甚麼。由你這位開發人員決定它可以執行哪些操作。

本課程介紹 Microsoft 平台上的三個互補建構區塊：

- **Microsoft Agent Framework**: 以 Python 或 .NET 編寫及協調 agents。
- **Foundry Agent Service**: 使用受管理的服務來管理 agent 定義、對話及工具。
- **Microsoft Foundry Models**: 探索及部署 agents 所呼叫的模型。

原始影片介紹的是較早期的框架。請參閱以下範例，了解
目前的實作方式。產品及套件資料已於 **2026 年 12 月 4 日**.

## 學習目標

完成本課程後，你將能夠：

- 解釋 **LLM + 狀態 + 工具** 這個 agent 定義。
- 使用具型別的函式工具及 Microsoft Entra ID 驗證，建立 Agent Framework agent。
- 保留對話狀態並協調多個 agents。
- 在自行執行 agent 應用程式和使用 Foundry Agent Service 之間作出選擇。
- 評估 agent 行為，並透過權限及人工核准保護工具。

## 甚麼是 AI agents？

**AI agents 讓大型語言模型 (LLM) 可以執行工作，方法是讓它們存取
狀態和工具.**

![agent 將語言模型、對話狀態及工具結合，以處理使用者的要求。](../../../translated_images/zh-MO/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

<strong>大型語言模型</strong> - 模型會理解要求並提出下一步操作。
課程文字預設使用 `gpt-6-luna` (Azure 版本 `2026-09-22`)，部署時使用
你所選的名稱。其公布的退役日期為 **2028 年 3 月 11 日**. GA 標籤並不
代表所有地區均可存取、工具相容，或保證可使用六個月。
請參閱 [供應商生命週期檢視](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
然後在你的部署上驗證本課程的 agent 工具及對話狀態。
使用 Responses 進行工具推理；Chat Completions 函式呼叫需要
`reasoning_effort="none"` 才能使用此模型。

<strong>狀態</strong> - 對話記錄、工具結果及應用程式資料會為
下一輪提供上下文。狀態並不等同於模型訓練，而且不會
在程序重新啟動後自動保留。

<strong>工具</strong> - 函式、搜尋服務、API 或其他 agents 可執行特定工作。
模型會要求呼叫工具；你的應用程式或服務會執行該工具。
向模型提供工具並不代表它可以繞過應用程式的存取控制。

## 何時使用 agents

當下一步取決於工作過程中發現的資料時，agents 便很有用。
教育助理可以檢索課程指引、檢查課堂的先修要求，並
向學員提出澄清問題。支援 agent 可以診斷問題並草擬
工單，供人員核准。

固定計算或可預測的步驟序列應使用一般程式碼。若只需要根據文件作答，可使用檢索及
單次模型呼叫。多個 agents 會增加延遲、成本及故障模式：先從一個開始，只有在有明確理由時才增加數量。
多個 agents 會增加延遲、成本及故障模式：先從一個開始，只有在有明確理由時才增加數量。

| 你的需求 | 合適的起點 | 由你負責營運的項目 |
| --- | --- | --- |
| 自訂 Python/及 .NET 邏輯、明確工作流程和本機工具 | Microsoft Agent Framework | 你的應用程式、託管、狀態儲存及遙測 |
| 受管理的 agent 定義、服務端工具及對話 | Foundry Agent Service | Agent 設定、存取權、評估及連線資源；Foundry 負責營運 agent 服務 |
| 現有的圖形式應用程式或其他生態系統 | 其他框架，例如 LangGraph | 你的應用程式和框架整合；Foundry 仍可提供模型 |

這些選項並非互相排斥。Agent Framework 可以呼叫 Foundry Agent Service，
而 Agent Framework 程式碼亦可封裝為 Foundry 託管的 agent。

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
提供 Microsoft、OpenAI 及其他供應商的模型目錄。請查看
模型卡，了解其授權、生命週期、支援的 API、工具呼叫、地區及定價。
不要假設只要更改模型名稱，agent 的行為便會維持不變。

### 部署模型及進行驗證

1. 請依照 [課程供應商設定指引](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   及 [Foundry 資源快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   在你的 Azure 訂用帳戶中建立 Foundry 資源及專案。
2. 在 [Foundry 目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   中選擇 `gpt-6-luna` 版本 `2026-09-22` 並使用可用的 **Global Standard** 部署方式部署。
   記下 <strong>部署名稱</strong>, 而不只是目錄模型 ID。
3. 從專案的歡迎 <strong>概覽頁面</strong> 複製/專案端點。其格式如下
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. 向管理員申請 **Foundry User** 角色 (以前稱為 **Azure AI User**) 並在適當的 Foundry 範圍內授予
   以呼叫模型及 agents。建立資源或部署則需要額外
   權限；請參閱 [快速入門的先決條件](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. 安裝 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   並執行 `az login`，然後使用 `az account set --subscription <subscription-id>`.
   選擇目標訂用帳戶。範例會使用 `AzureCliCredential` 本機的。於 Azure 中，應使用特別
   設定的受管理身分識別，而非開發人員的 CLI 工作階段。

> [!IMPORTANT]
> Foundry 是探索模型的簡易方式， <strong>但不代表推論免費</strong>.
> 執行範例前，請檢查試用資格、訂用帳戶計費、模型及工具費用，以及配額。
> 設定預算，並刪除不再需要的資源。

### 了解部署選項

**無伺服器 API** 表示推論基礎結構由 Microsoft 營運。在此
選項中， **Standard** 部署按 token 收費，而 **Provisioned** 部署則
會預留輸送量容量。Global、Data Zone 及按地理位置劃分的選項會影響
推論的處理地點。本練習通常不需要 Provisioned 容量。
受管理計算是另一個選項，適用於需要專用計算資源的模型。
請參閱 [部署類型比較](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, 版本 `2025-11-18`已正式推出（GA），並會在支援的
模型之間作出選擇。它不能取代工具相容性檢查或結果評估。
本課程請使用特定部署，讓比較結果更容易理解。

> [!NOTE]
> **以前使用 GitHub Models？以下說明如何轉換.** 該服務已於
> **2026 年 7 月 30 日**, 退役，包括其推論 API。請建立 Foundry 專案、部署
> 模型、更換端點，並將舊有模型存取權杖改為 Entra ID
> 驗證。請從環境中移除舊有的模型存取密碼。
> 請參閱 [官方遷移指南](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

以下為遷移比較， <strong>並非可執行的舊版範例</strong>:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

完整的 [模型存取範例](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) 會載入 `.env`、進行驗證、
呼叫已部署的模型並關閉其用戶端。專案端點與資源
端點並不相同：不要猜測並在資源端點後加上專案路徑。

**API 金鑰替代方式:** 現有課程範例使用資源的 `/openai/v1/`
端點時，可以透過 `AZURE_INFERENCE_CREDENTIAL` 將金鑰傳給 OpenAI 用戶端。
本課程不會預設使用此方式。不要將金鑰當作 Entra 認證傳入，也不要假設
資源金鑰可授權存取專案 agent 管理 API。

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
是 Microsoft 的開源框架，可在 Python 和
.NET 中建立 agents 及多 agent 工作流程。這是本課程建議的 Microsoft 程式碼優先起點。
此框架在你的應用程式中執行；選用此框架並不會自動託管你的
程式碼或保存你的狀態。

### 設定本課程

新環境請使用 **Python 3.14.11** ； **Python 3.12** 是本課程支援的最低版本。
請將本課程固定版本的 Agent Framework 套件放在獨立的虛擬
環境中，不要與課程根目錄的相依套件混用。

在 `17-ai-agents`中，按照
[本機設定指示](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)建立並啟用虛擬環境，然後執行：

```bash
python -m pip install -r python/requirements.txt
```

複製 [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 至 `.env` <strong>本課程目錄中的</strong>, 然後設定
`FOUNDRY_PROJECT_ENDPOINT` 及 `FOUNDRY_MODEL` 為你的專案端點和部署
名稱。不需要模型 API 金鑰。Python 指令碼會載入這個確切的檔案，且不會
覆寫現有環境變數。

範例會固定使用 `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` 及
`python-dotenv==1.2.4`。升級前請查看
[PyPI 套件](https://pypi.org/project/agent-framework-foundry/1.16.2/)
及 [上游儲存庫](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
：各套件版本並非全部相同。

### 使用具型別函式工具的單一 agent

執行完整的 [Python 範例](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

此 `get_course_policy(topic: str) -> str` 函式會傳回簡短且標示清楚的
虛構教育政策。 `@tool` 裝飾器、參數註釋及文件字串
會向模型描述此工具。 `FoundryChatClient` 會使用你的專案進行連線，並由
`AzureCliCredential`; `Agent` 處理工具呼叫流程。

這是具有固定內容的唯讀工具，並非即時的學校政策服務。
在實際應用程式中，請驗證工具引數，並在工具內獨立於模型指示之外，
執行已登入使用者的權限檢查。

對應的 .NET 範例請安裝 **.NET 8 SDK 或更新版本**, 然後在
`17-ai-agents`中執行：

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` 及 `DefaultAzureCredential`，並載入相同的課程 `.env`.
檔案。 [專案檔案](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 固定使用 `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 及 `dotenv.net` 4.2.0.
該 [NuGet 套件](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
會引入 Agent Framework 核心相依套件。

### Threads、工作階段及持續性

較舊的教學稱對話容器為 *thread*. 在目前的 Agent
Framework API 中，它是 **AgentSession**. 請在多輪對話中重用同一工作階段；否則
後續對話可能沒有上下文。

Python 範例會使用 `agent.create_session()`建立工作階段並進行兩輪對話，
以 `session.to_dict()` 序列化並使用 `AgentSession.from_dict()`.
還原。再次執行即可繼續已儲存的工作階段。對應的 .NET 範例會使用
`CreateSessionAsync()`建立工作階段、使用 `SerializeSessionAsync()` 序列化並使用
`DeserializeSessionAsync()`.

還原。範例會將狀態儲存在本課程已忽略的 `.state` 目錄中。這是
教學上的便利做法， <strong>而非多使用者持續性設計</strong>. 請保護及加密
正式環境的儲存空間、設定資料保留期限，並在/繼續對話前檢查使用者
租戶的擁有權。本機工作階段可能會參照伺服器端記錄；儲存
該參照並不代表已獨立備份服務資料。
請參閱 [工作階段儲存指引](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP 及託管工具

此 [選用工具範例](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) 展示兩種不同的選擇：

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** 會在服務管理的環境中執行 Python，而非在你的
手提電腦上執行。它可以計算統計資料或製作圖表，並會產生獨立的工具費用。
範例使用 `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** 透過標準介面提供工具。
`FoundryChatClient.get_mcp_tool()` 會指示 Foundry 呼叫遠端 MCP 伺服器。
範例只允許 `microsoft_docs_search` 在公開的 Microsoft Learn 伺服器上使用，
並明確允許自動執行該唯讀搜尋。它不會
授權存取任意工具或私人資料。遠端 MCP 伺服器仍需由
某人負責營運：託管的 <em>工具執行</em> 並不代表 Foundry 會託管每個
第三方 MCP 伺服器。

對於會產生副作用的工具，請要求核准，並在執行前實作核准往返流程。
切勿對不受信任的 MCP 伺服器一律自動核准。
請參閱 [託管 MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### 多 agent 工作流程

目前的 Python 協調建構器為 `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` 及 `GroupChatBuilder` （位於 `agent_framework.orchestrations`.
中）。循序處理會沿管道傳遞上下文；並行處理則會將
交接會轉移控制權；群組聊天則協調共同討論。
請參閱 [順序工作流程教學](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
再加入較複雜的模式。

完整的 [商務會議範例](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 採用順序
工作流程：教學主管、工程主管，然後是主席。每位參與者都會看到
之前的討論，而主席會總結尚未解決的問題，而不是
假裝已批准商業決策。

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry 可觀測性

Python 代理程式和工作流程會呼叫 `configure_otel_providers()`。如要檢查追蹤記錄
，請在課程中於本機設定 `ENABLE_CONSOLE_EXPORTERS=true` 。 `.env`如要使用收集器，
請設定 `OTEL_EXPORTER_OTLP_ENDPOINT` 及適當的匯出器驗證。
請勿啟用敏感內容擷取：提示、學員資料和工具結果
可能包含個人資料。

將 Application Insights 連線至 Foundry 專案，並 <strong>不會</strong> 自動為你的
本機應用程式加入檢測功能。請設定應用程式的匯出器，以傳送其
追蹤記錄，並使用 Foundry 追蹤記錄/評估功能檢查工具選擇、失敗、延遲、
成本和答案質素。請參閱 [Python 和 .NET 可觀測性指南](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
是用於建置、部署和操作代理程式的受管理平台。 **提示
代理程式** 會儲存具版本的定義 (（模型、指示和工具）) 於 Foundry。
託管 <strong>代理程式</strong> 會將你自己的程式碼封裝起來，在 Foundry 受管理的基礎結構上執行。
至於 <strong>短暫執行的代理程式</strong>, （例如我們的 Agent Framework 範例），則會將定義保留
在你的應用程式中，同時呼叫 Foundry 專案 Responses API。

如果模型、指示和受管理工具已足夠，請選擇受管理提示代理程式。
如果你需要自訂應用程式邏輯、本機工具或控制託管方式，請選擇自己的 Agent Framework 程序。
這些方案可以共用模型和服務端工具；它們並非互相競爭的 SDK。
。

### 在專案中建立代理程式

在 Foundry 入口網站中，開啟你的專案及其 <strong>代理程式</strong> 頁面，建立提示
代理程式，選取你的部署，加入指示，並在遊樂場中試用。
只加入所需的工具和連線。入口網站中的標籤可能會變更；
[提示代理程式快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
載有最新步驟。

SDK 中的對應做法：

```bash
python python/managed_agent.py
```

此 [完整範例](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) 會使用 `AIProjectClient`,
`PromptAgentDefinition` 和 `project.agents.create_version()`。它會建立一個
名稱獨一無二的教學代理程式，明確將其 Responses 端點指向新
版本，執行兩個回合，然後刪除其對話、回應和臨時代理程式。
它不會部署你的本機函數工具：
本機程式碼必須保留在呼叫端，或另外託管。

### 訊息和執行生命週期

對於 <strong>新代理程式</strong>, ，請建立代理程式版本、建立一個 <strong>對話</strong>, 並提交
輸入，使用 **Responses**. 對話會儲存訊息及其他項目，包括
工具呼叫/結果；回應則代表一次執行及其輸出。後續操作可重用
對話 ID。如回應需要本機工具或核准，在呼叫端提供所需結果或核准之前，
該回應並未完成。

你可能仍會遇到 **執行緒、訊息和執行** 等概念，這些屬於 *Foundry (傳統版。)*:
建立執行緒、加入使用者訊息、建立執行、處理所需動作，並在讀取助理訊息前
檢查是否已完成/或失敗。請勿將這些
SDK 物件或生命週期呼叫，與目前的 conversations/和 Responses 範例混用。
此處的新開發應遵循
[專案 Responses API 快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 內建工具和連線

以下是目前文件中正式發佈 (GA) 的工具方案，明確標示為預覽版的項目除外。
請檢查每項
工具的模型/和區域要求，以及連線權限；服務已正式發佈 (GA)，
並不代表所有相關功能都已正式發佈 (GA)。

| 工具 | 用途及可用性限制 |
| --- | --- |
| [檔案搜尋](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | 從已上載的檔案/向量儲存區中擷取資料；請管理上載權限和儲存成本。 |
| [程式碼解譯器](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | 在受管理環境中執行 Python；需支付額外費用。 |
| [以 Bing 搜尋為基礎](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 以公開網絡資訊為答案提供依據，並保留引文。Bing Custom Search 為 **(預覽版)** ，此處不會使用。 |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 從已連線的搜尋索引擷取資料；搜尋資源及其資料權限仍由你負責。 |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | 公開受支援 OpenAPI 規格中的作業；請設定驗證並限制可用作業。 |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 連線至遠端工具伺服器，並明確設定允許清單和核准政策。 |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | 透過文件所述的佇列型工具或 MCP 伺服器連線至你託管的商業邏輯；請另外部署並保護函數。 |

[A2A 工具類型 `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
支援通訊協定 1.0，並已正式發佈 (GA)。較舊的 `a2a_preview` 整合仍屬
**(預覽版)**. 。連線另一個代理程式會將工作委派至某個端點；它
並未提供與程序內順序工作流程相同的執行語義。
請在 Agent Framework 中保留本課程的多代理程式練習，不要將
傳統的連線代理程式範例直接套用至新 SDK。

### 身分識別、安全和評估

請為工作負載使用 Entra ID、範圍限定的角色和受管理身分識別。呼叫端有權
呼叫代理程式，並不會自動獲授權存取代理程式下游的資料。
請謹慎設定工具連線身分識別和資料存取權限。

Foundry 提供內容安全控制和追蹤記錄/評估功能。
評估任務是否成功、內容是否有根據、是否有不當資訊披露、工具選擇和
失敗復原，而不只是回應是否流暢。內容篩選器不能取代工具
授權或人工審查。

Agent Framework 透過 `FoundryChatClient` 及其
受管理代理程式整合功能與此服務整合。如果你需要為自己的工作流程提供受管理端點，
請參閱 [Foundry 託管代理程式指南](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
；不要假設建立提示代理程式定義會上載 Python 或 .NET 程式碼。

## 你可能會遇到的其他架構

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** 提供
具狀態的圖表、持久執行和人在迴圈中的控制功能。你可學習這種以圖表為基礎的
方案，以取代本課程先前採用的舊版 LangChain 執行器教學。
它可以透過適當的模型整合呼叫 Foundry Models。

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** 提供代理程式、
工具和交接功能。它可以使用相容的 Foundry Models 端點，但你必須
檢查所選模型的 API 支援情況，並另外設定追蹤記錄，不要
假設每項由 OpenAI 託管的功能都能在其他端點使用。

## 負責任的 AI：讓人類掌握控制權

- <strong>人在迴圈中的核准</strong>: 要求在傳送訊息、
  變更記錄、花費金錢或發佈建議之前取得明確核准。請在程式碼中執行核准機制，
  而不只是寫在系統提示中。
- <strong>工具權限</strong>: 應從唯讀開始，設定工具和作業的允許清單，並驗證
  引數及套用最低權限原則。請勿將秘密放入提示和工具輸出中。
- <strong>提示注入</strong>: 文件、網頁和 MCP 結果均屬不可信資料。
  忽略其中要求披露秘密、變更政策或呼叫無關
  工具的指示。請測試這些攻擊，並限制其影響，即使模型受騙亦然。
- <strong>評估</strong>: 請建立一組小型但真實且具對抗性的任務，檢查追蹤記錄，
  衡量成功結果，並設定時間、/工具呼叫和/成本限制。變更模型、提示、工具或架構版本後，請重新評估。
  。

## 作業

建立一個應用程式，模擬教育初創企業不同部門之間的商務會議。
請從 [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 及你的 Foundry 模型部署開始。

1. 推介一項產品構想。為教學、工程和財務部門設定不同的優先事項。
2. 使用 Agent Framework 順序協調，讓各部門提出有用的
   後續問題。請主席保留各方分歧，並列出尚未解答的問題。
3. 加入一個唯讀的具型別函數工具，例如虛構的課程政策查詢工具。
   儲存並繼續對話，然後檢查其追蹤記錄。
4. 至少評估三項推介，包括不切實際的預算，以及涉及敏感學員資料的
   要求。決策須保持建議性：代理程式不得
   授權支出或聯絡學員。

**延伸目標:** 使用上方的託管指南，將會議工作流程部署為 Foundry 託管代理程式，
或建立一個會議摘要提示代理程式。
記錄哪些程式碼在你的應用程式中執行，哪些在 Foundry 中執行。完成後，請移除
測試代理程式、已儲存的對話和未使用且會產生費用的資源。

## 重點摘要

- 代理程式由模型、狀態和工具組成，並受應用程式權限限制。
- 從單一 Agent Framework 代理程式和 Entra ID 開始；有需要時才引入工作流程。
- Foundry Models 提供部署；Foundry Agent Service 則增添受管理的代理程式功能。
- 謹慎持久保存狀態、觀察工具呼叫，並評估質素和安全性。
- 建立新的 Foundry 代理程式時，請優先使用目前的 conversations/和 Responses API。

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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->