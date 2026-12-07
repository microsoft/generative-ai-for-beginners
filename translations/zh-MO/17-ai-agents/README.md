[![AI 智能代理課程影片 (於 2026 年 12 月更新前錄製)](../../../translated_images/zh-MO/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# 建立 AI 智能代理

## 簡介

AI 智能代理結合語言模型、工具和對話狀態。代理不僅
會建議應採取的行動，還可以選擇可用工具、檢查結果，並
決定下一步。作為開發者，你決定代理可以執行哪些操作。

本課介紹 Microsoft 平台上三個互補的組成部分：

- **Microsoft Agent Framework**: 使用 Python 或 .NET 編寫及協調智能代理。
- **Foundry Agent Service**: 使用託管服務管理智能代理定義、對話和工具。
- **Microsoft Foundry Models**: 探索及部署智能代理所調用的模型。

原影片介紹的是較早期的框架。請參照以下範例實作
目前的版本。產品及套件資訊已於 **2026 年 12 月 4 日**.

## 學習目標

完成本課後，你將能夠：

- 解釋智能代理的 **LLM + 狀態 + 工具** 定義。
- 使用具型別的函式工具和 Microsoft Entra ID 驗證，建立 Agent Framework 智能代理。
- 保留對話狀態並協調多個智能代理。
- 選擇自行執行智能代理應用程式，或使用 Foundry Agent Service。
- 評估智能代理的行為，並透過權限和人工審批保護工具。

## 甚麼是 AI 智能代理？

**AI 智能代理讓大型語言模型 (LLM) 能夠透過存取
狀態和工具來執行任務.**

![智能代理結合語言模型、對話狀態和工具，以處理使用者的請求。](../../../translated_images/zh-MO/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

<strong>大型語言模型</strong> — 模型解讀請求並提出下一步行動。
Foundry 目錄中的例子包括 `gpt-5-mini` (版本 `2025-08-07`),
`gpt-5.4-mini` (版本 `2026-03-17`) 及 `Llama-3.3-70B-Instruct`。根據
已查閱的 (GA) ，這些模型均已正式推出，詳見
[模型生命週期表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
正式推出並不代表模型在所有地區均可使用，或與所有工具相容。本課
使用課程預設的 `gpt-5-mini`，並以你選擇的名稱部署。

<strong>狀態</strong> — 對話記錄、工具結果和應用程式資料為
下一輪互動提供上下文。狀態與模型訓練不同，亦不會
在程序重新啟動後自動保留。

<strong>工具</strong> — 函式、搜尋服務、API 或其他智能代理執行特定任務。
模型會請求調用工具；你的應用程式或服務負責執行。
向模型提供工具，並不代表允許它繞過應用程式的存取控制。

## 何時使用智能代理

當下一步取決於執行任務期間獲得的資訊時，智能代理便十分有用。
教育助理可以擷取課程指引、檢查課堂先修要求，並
向學習者提出釐清問題。支援代理可以診斷問題，並草擬
工單供人員審批。

固定計算或可預測的流程應使用一般程式碼。如果只需要
根據文件作答，便可使用檢索及單次模型調用。多個智能代理
會增加延遲、成本和故障情況：先從一個開始，只在有明確理由時才增加。

| 你的需求 | 合適的起點 | 你需要管理的項目 |
| --- | --- | --- |
| 自訂 Python/.NET 邏輯、明確的工作流程及本機工具 | Microsoft Agent Framework | 你的應用程式、託管環境、狀態儲存及遙測 |
| 託管的智能代理定義、服務端工具及對話 | Foundry Agent Service | 智能代理設定、存取權、評估及連接的資源；Foundry 負責運行智能代理服務 |
| 現有的圖形架構應用程式或其他生態系統 | 其他框架，例如 LangGraph | 你的應用程式及框架整合；Foundry 仍可提供模型 |

這些選項並非互相排斥。Agent Framework 可以調用 Foundry Agent Service，
而 Agent Framework 程式碼亦可封裝為 Foundry 託管智能代理。

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
提供包含 Microsoft、OpenAI 及其他供應商模型的目錄。請查看
模型資訊卡，了解其授權、生命週期、支援的 API、工具調用、地區及定價。
不要假設更改模型名稱後，智能代理的行為仍會保持不變。

### 部署模型並驗證身分

1. 按照 [課程供應商設定指南](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   及 [Foundry 資源快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   在你的 Azure 訂閱中建立 Foundry 資源及專案。
2. 在 [Foundry 目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   中選擇 `gpt-5-mini` ，並使用可用的 **Global Standard** 部署選項進行部署。
   記錄 <strong>部署名稱</strong>, ，不要只記錄目錄中的模型 ID。
3. 從專案的歡迎 <strong>專案端點</strong> 頁面/概覽頁面複製。其格式如下
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. 請管理員在適當的 Foundry 範圍內授予你 **Foundry User** 角色 (前稱 **Azure AI User**) ，
   以便調用模型及智能代理。建立資源或部署需要額外
   權限；請參閱 [快速入門先決條件](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. 安裝 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   ，執行 `az login`，並使用以下指令選擇所需訂閱： `az account set --subscription <subscription-id>`.
   範例在本機使用 `AzureCliCredential` 。在 Azure 中，應優先使用經刻意
   設定的受控身分，而非開發者的 CLI 工作階段。

> [!IMPORTANT]
> Foundry 讓你輕鬆探索模型， <strong>但不保證提供免費推論</strong>.
> 執行範例前，請檢查試用資格、訂閱計費、模型及工具收費，以及配額。
> 設定預算，並移除不再需要的資源。

### 了解部署選項

**Serverless API** 表示由 Microsoft 管理推論基礎設施。在此
選項下， **Standard** 部署按 token 收費，而 **Provisioned** 部署
會預留輸送量容量。Global、Data Zone 及地理位置選項會影響
推論處理的地點。本練習通常不需要預留容量。
Managed compute 是針對需要專用運算資源的模型而設的另一個選項。
請參閱 [部署類型比較](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, 版本 `2025-11-18`已正式推出，並會從支援的底層
模型中作出選擇。這不能取代工具相容性檢查或結果評估。
本課請使用特定部署，以便更容易解讀比較結果。

> [!NOTE]
> **曾使用 GitHub Models？以下是轉換方法.** 該服務已於
> **2026 年 7 月 30 日**, 停用，當中包括其推論 API。請建立 Foundry 專案、部署
> 模型、更換端點，並以 Entra ID 驗證取代舊的模型存取權杖。
> 從環境中移除舊的模型存取秘密。
> 請參閱 [官方遷移指南](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

以下是遷移比較， <strong>並非可執行的舊版範例</strong>:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

完整的 [模型存取範例](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) 會載入 `.env`、進行驗證、
調用已部署的模型，並關閉其用戶端。專案端點與資源
端點不同：不要自行猜測並將專案路徑附加到資源端點。

**API 金鑰替代方案:** 現有課程範例若使用資源的 `/openai/v1/`
端點，可以將來自 `AZURE_INFERENCE_CREDENTIAL` 的金鑰傳給 OpenAI 用戶端。
這並非本課的預設方式。不要將金鑰當作 Entra 認證傳入，也不要假設
資源金鑰可授予專案智能代理管理 API 的存取權。

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
是 Microsoft 為 Python 及
.NET 智能代理和多代理工作流程而設的開源框架。本課建議以它作為程式碼優先的起點。
此框架在你的應用程式中執行；選用它並不會自動託管
程式碼或持久保存狀態。

### 設定本課環境

請使用 **Python 3.11+**. 。雖然部分 Foundry SDK 支援 Python 3.10，目前的
Agent Framework 套件需要 3.11 或以上版本。本課專用的依賴項
不會改變課程其餘部分的 Python 要求。

從 `17-ai-agents`出發，按照
[本機設定指引](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)建立並啟用虛擬環境，然後執行：

```bash
python -m pip install -r python/requirements.txt
```

將 [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 複製至 `.env` <strong>本課目錄中</strong>, ，然後將
`FOUNDRY_PROJECT_ENDPOINT` 及 `FOUNDRY_MODEL` 設定為你的專案端點及部署
名稱。無須模型 API 金鑰。Python 指令碼會載入這個指定檔案，並且不會
覆寫現有環境變數。

範例固定使用 `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` 及
`python-dotenv==1.2.4`的指定版本。升級前請查看
[PyPI 套件](https://pypi.org/project/agent-framework-foundry/1.16.2/)
及 [上游儲存庫](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
：各套件的版本並非完全相同。

### 使用具型別函式工具的單一智能代理

執行完整的 [Python 範例](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

函式 `get_course_policy(topic: str) -> str` 會傳回一段簡短且標示清楚的
虛構教育政策。裝飾器 `@tool` 、參數型別註解及文件字串
會向模型描述工具。 `FoundryChatClient` 使用以下方式連接到你的專案：
`AzureCliCredential`; `Agent` 負責處理工具調用迴圈。

這是具有固定內容的唯讀工具，並非即時學校政策服務。
在實際應用程式中，應在工具內驗證工具參數並強制執行已登入使用者的
權限檢查，且不應依賴模型的指示。

若要執行等效的 .NET 範例，請安裝 **.NET 8 SDK 或以上版本**, ，然後從
`17-ai-agents`執行：

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` 及 `DefaultAzureCredential`，並載入本課相同的 `.env`.
此 [專案檔案](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 固定使用 `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 及 `dotenv.net` 4.2.0.
此 [NuGet 套件](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
會引入 Agent Framework 的核心依賴項。

### 執行緒、工作階段和持久儲存

較舊的教學將對話容器稱為 <em>執行緒</em>. 。在目前的 Agent
Framework API 中，它稱為 **AgentSession**. 。請在各輪對話中重用同一個工作階段，否則
後續提問可能缺少上下文。

Python 範例使用以下方式建立工作階段： `agent.create_session()`，執行兩輪對話，
使用 `session.to_dict()` 將其序列化，並使用以下方式還原： `AgentSession.from_dict()`.
再次執行即可繼續已儲存的工作階段。等效的 .NET 範例使用以下方式建立工作階段：
`CreateSessionAsync()`，使用 `SerializeSessionAsync()` 將其序列化，並使用以下方式還原：
`DeserializeSessionAsync()`.

範例將狀態儲存在本課被忽略的 `.state` 目錄下。這只是
方便教學的做法， <strong>並非多使用者持久儲存設計</strong>. 請保護及加密
正式環境的儲存空間、設定保留期限，並在繼續對話前檢查使用者/租戶的擁有權。
本機工作階段可能會參照伺服器端記錄；儲存
該參照並不等同於對服務資料進行獨立備份。
請參閱 [工作階段儲存指引](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP 和託管工具

此 [可選工具範例](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) 示範兩種不同的選擇：

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** 在由服務管理的環境中執行 Python，而非在你的
手提電腦上執行。它可以計算統計數據或產生圖表，並會另行收取工具費用。
範例使用 `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** 透過標準介面提供工具。
`FoundryChatClient.get_mcp_tool()` 指示 Foundry 調用遠端 MCP 伺服器。
範例只允許在公開的 Microsoft Learn 伺服器上使用 `microsoft_docs_search` ，
並明確允許自動執行該唯讀搜尋。它不會
授予任意工具或私人資料的存取權。遠端 MCP 伺服器仍需要
有人管理：託管的 <em>工具執行</em> 不代表 Foundry 會託管所有
第三方 MCP 伺服器。

對於有副作用的工具，應要求審批，並在執行前實作
完整的審批往返流程。切勿對不受信任的 MCP 伺服器一律自動批准。
請參閱 [託管 MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### 多智能代理工作流程

目前 Python 的協調建構器包括 `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` 及 `GroupChatBuilder` ，位於 `agent_framework.orchestrations`.
。順序處理會沿管線傳遞上下文；並行處理會分派
工作；交接會轉移控制權；群組聊天則協調共同討論。
在加入更複雜的模式之前，請參閱 [順序工作流程教學](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
。

完整的 [商務會議範例](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 使用順序
工作流程：先由教學主管發言，再由工程主管發言，最後由主席發言。每位參與者都會看到
先前的討論，而主席會總結尚未解決的問題，而不是
假裝業務決策已獲批准。

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry 可觀測性

Python 代理及工作流程會呼叫 `configure_otel_providers()`。如要在本機檢查追蹤記錄，
請在課程的 `ENABLE_CONSOLE_EXPORTERS=true` 中設定 `.env`。如要使用收集器，
請設定 `OTEL_EXPORTER_OTLP_ENDPOINT` 及適當的匯出器驗證。
請保持停用敏感內容擷取功能：提示、學習者資料及工具結果
可能包含個人資料。

將 Application Insights 連接至 Foundry 專案 <strong>不會</strong> 自動為你的
本機應用程式加入檢測。請設定應用程式的匯出器以傳送其
追蹤記錄，並使用 Foundry 追蹤/評估功能來檢查工具選擇、失敗情況、延遲、
成本及答案品質。請參閱 [Python 和 .NET 可觀測性指南](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
是用於建立、部署及操作代理的受管理平台。 **提示
代理** 會在 Foundry 中儲存一個版本化定義 (模型、指示及工具) 。
而 <strong>託管代理</strong> 會將你自己的程式碼封裝，在 Foundry 管理的基礎設施上執行。
至於 <strong>臨時代理</strong>, ，例如我們的 Agent Framework 範例，會將其定義保留在
你的應用程式中，同時呼叫 Foundry 專案的 Responses API。

當模型、指示及受管理工具已足夠時，可選擇受管理的提示代理。
當你需要自訂應用程式邏輯、
本機工具或託管控制權時，則可選擇自己的 Agent Framework 程序。這些途徑可以共用模型及
服務端工具；它們並非互相競爭的 SDK。

### 在專案中建立代理

在 Foundry 入口網站中，開啟你的專案及其 **Agents** 頁面，建立一個提示
代理，選擇你的部署、新增指示，並在遊樂場中試用。
只新增所需的工具和連接。入口網站的標籤可能會變更；
[提示代理快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
載有最新步驟。

使用 SDK 的對應做法如下：

```bash
python python/managed_agent.py
```

此 [完整範例](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient`,
`PromptAgentDefinition` 及 `project.agents.create_version()`。它會建立一個
名稱獨一無二的教學代理，明確將其 Responses 端點路由至新
版本，執行兩輪互動，然後刪除其對話、回應及臨時代理
。它不會部署你的本機函式工具：
本機程式碼必須保留在呼叫端，或另行託管。

### 訊息與執行生命週期

對於 <strong>新代理</strong>, ，請建立代理版本、建立 <strong>對話</strong>, ，然後使用
以下項目提交輸入： **Responses**. 對話會儲存訊息及其他項目，包括
工具呼叫/結果；回應則代表一次執行及其輸出。後續互動請重用
對話 ID。需要本機工具或批准的回應，必須待
呼叫端提供所需結果或批准後才算完成。

你仍可能在 **執行緒、訊息及執行** 等概念中遇到 *Foundry (傳統版)*:
建立執行緒、新增使用者訊息、建立執行、處理所需動作，並在讀取助理訊息前
檢查完成/失敗情況。不要將這些
SDK 物件或生命週期呼叫與目前的對話/Responses 範例混用。
此處的新開發遵循
[專案 Responses API 快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 內建工具與連接

除明確標示為預覽版的項目外，以下均為目前文件中已正式推出的工具途徑。請檢查每個
工具的
模型/地區要求及連接權限；服務已正式推出
並不代表所有相關功能均已正式推出。

| 工具 | 用途及可用範圍 |
| --- | --- |
| [檔案搜尋](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | 從已上載的檔案/向量儲存區擷取資料；管理上載權限及儲存成本。 |
| [程式碼解譯器](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | 在受管理的環境中執行 Python；須支付額外費用。 |
| [使用 Bing Search 進行事實依據查詢](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 以公開網頁資訊作為答案依據並保留引用來源。Bing Custom Search 為 **(預覽版)** ，此處不會使用。 |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 從已連接的搜尋索引擷取資料；搜尋資源及其資料權限仍由你負責。 |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | 公開受支援 OpenAPI 規格中的操作；設定驗證並限制可用操作。 |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 透過明確的允許清單及批准政策連接遠端工具伺服器。 |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | 透過文件所述的佇列式工具或 MCP 伺服器連接你託管的業務邏輯；另行部署並保護該函式。 |

[A2A 工具類型 `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
支援協定 1.0，並已正式推出。較舊的 `a2a_preview` 整合仍處於
**(預覽階段)**. 連接另一個代理會透過端點委派工作；這
並不提供與程序內順序工作流程相同的執行語義。
請將本課程的多代理練習保留在 Agent Framework 中，而不要將
傳統連接代理範例複製到新 SDK。

### 身分、安全與評估

工作負載應使用 Entra ID、範圍限定的角色及受管理身分。呼叫者有權
叫用代理，並不代表自動獲授權存取其下游資料。
請審慎設定工具連接身分及資料存取權限。

Foundry 提供內容安全控制及追蹤/評估功能。
除了回應流暢度，還要評估任務成功率、依據充分性、不當披露、工具選擇及
故障復原。內容篩選器不能取代工具
授權或人工審核。

Agent Framework 透過 `FoundryChatClient` 及其
受管理代理整合與此服務連接。如果你需要為自己的工作流程提供受管理端點，
請參閱 [Foundry 託管代理指南](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
不要以為建立提示代理定義就會上載 Python 或 .NET 程式碼。

## 你可能會遇到的其他框架

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** 提供
有狀態圖形、持久執行及人類參與控制。它是以圖形為基礎的學習選項，
可取代本課程原有的舊版 LangChain 執行器教學。
它可透過適當的模型整合呼叫 Foundry Models。

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** 提供代理、
工具及交接功能。它可以使用相容的 Foundry Models 端點，但你必須
檢查所選模型的 API 支援情況並另行設定追蹤，不要
以為其他端點具備所有由 OpenAI 託管的功能。

## 負責任的 AI：讓人保持控制權

- <strong>人類參與的批准</strong>: 在傳送訊息、
  更改記錄、支出款項或發佈建議前，必須獲得明確批准。請在程式碼中強制執行批准程序，
  不要只依賴系統提示。
- <strong>工具權限</strong>: 先採用唯讀模式，為工具及操作設定允許清單，驗證
  參數並遵循最低權限原則。不要將密鑰放在提示或工具輸出中。
- <strong>提示注入</strong>: 文件、網頁及 MCP 結果均為不可信資料。
  應忽略其中要求洩露密鑰、更改政策或呼叫不相關
  工具的指示。測試這些攻擊，並限制模型受騙時可能造成的影響。
- <strong>評估</strong>: 建立一小組真實及對抗性任務，檢查追蹤記錄，
  衡量成功結果，並設定時間/工具呼叫/成本限制。在
  更改模型、提示、工具或框架版本後重新評估。

## 作業

建立一個應用程式，模擬一間
教育初創企業各部門之間的商務會議。從 [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 及你的 Foundry 模型部署開始。

1. 提出一個產品構想。為教學、工程及財務部門設定不同的優先事項。
2. 使用 Agent Framework 順序協調，讓各部門提出有用的
   後續問題。讓主席保留不同意見並列出尚未解答的問題。
3. 新增一個唯讀的具型別函式工具，例如虛構課程政策查詢工具。
   儲存並恢復對話，然後檢查其追蹤記錄。
4. 評估至少三個產品提案，包括不切實際的預算，以及一項
   涉及敏感學習者資料的請求。決策只供參考：代理不能
   批准支出或聯絡學習者。

**進階目標:** 使用上述託管指南，將會議工作流程
部署為 Foundry 託管代理，或建立一個總結會議的受管理提示代理。
記錄哪些程式碼在你的應用程式中執行，哪些在 Foundry 中執行。完成後，刪除
測試代理、已儲存的對話及未使用的收費資源。

## 重點摘要

- 代理由模型、狀態及工具組成，並受應用程式權限限制。
- 從一個 Agent Framework 代理及 Entra ID 開始；只在需要時引入工作流程。
- Foundry Models 提供部署；Foundry Agent Service 增加受管理代理功能。
- 審慎保存狀態、觀察工具呼叫，並同時評估品質與安全性。
- 新的 Foundry 代理應優先使用目前的對話/Responses API。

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