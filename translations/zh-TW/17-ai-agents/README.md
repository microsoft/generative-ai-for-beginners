[![AI 代理程式課程影片 (本影片錄製於 2026 年 12 月更新之前)](../../../translated_images/zh-TW/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# 建置 AI 代理程式

## 簡介

AI 代理程式結合語言模型、工具與對話狀態。代理程式不只是
建議該怎麼做，還能選擇可用的工具、檢視其結果，並
決定下一步該做什麼。您，也就是開發人員，決定它可以採取哪些動作。

本課程將介紹 Microsoft 平台上的三個互補建構區塊：

- **Microsoft Agent Framework**: 使用 Python 或 .NET 撰寫及協調代理程式。
- **Foundry Agent Service**: 使用受控服務管理代理程式定義、對話及工具。
- **Microsoft Foundry Models**: 探索並部署代理程式所呼叫的模型。

原始影片介紹的是較早期的架構。請依照下方範例，了解
目前的實作方式。產品與套件資訊已於 **2026 年 12 月 4 日**.

## 學習目標

完成本課程後，您將能夠：

- 說明代理程式的 **LLM + 狀態 + 工具** 定義。
- 使用具型別的函式工具和 Microsoft Entra ID 驗證，建置 Agent Framework 代理程式。
- 保留對話狀態並協調多個代理程式。
- 選擇自行執行代理程式應用程式，或使用 Foundry Agent Service。
- 評估代理程式行為，並透過權限和人工核准保護工具。

## 什麼是 AI 代理程式？

**AI 代理程式讓大型語言模型 (LLM) 能夠執行工作，方法是讓它們存取
狀態與工具.**

![代理程式結合語言模型、對話狀態與工具，以回應使用者的要求並採取行動。](../../../translated_images/zh-TW/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

<strong>大型語言模型</strong> - 模型會解讀要求，並提出下一個動作。
Foundry 目錄中的範例包括 `gpt-5-mini` (版本 `2025-08-07`),
`gpt-5.4-mini` (版本 `2026-03-17`) 以及 `Llama-3.3-70B-Instruct`。這些模型已
正式推出 (GA) 在已查閱的
[模型生命週期表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
正式推出不代表所有區域都能使用，也不代表與所有工具相容。本課程
使用課程預設模型， `gpt-5-mini`並以您選擇的名稱進行部署。

<strong>狀態</strong> - 對話記錄、工具結果和應用程式資料會提供
下一輪所需的背景資訊。狀態不等同於模型訓練，而且不會
在程序重新啟動後自動保留。

<strong>工具</strong> - 函式、搜尋服務、API 或其他代理程式可執行特定工作。
模型會要求呼叫工具；您的應用程式或服務會執行該工具。
提供工具給模型，不代表它有權略過應用程式的存取控制。

## 何時使用代理程式

如果下一個步驟取決於工作期間發現的資訊，代理程式就很實用。
教育助理可能會擷取課程指引、檢查課程先修條件，並
向學習者提出釐清問題。支援代理程式可能會診斷問題，並草擬
一張待人員核准的支援單。

固定計算或可預測的順序請使用一般程式碼。如果只需要根據文件產生答案，請使用擷取功能搭配
單次模型呼叫。多個代理程式會增加延遲、成本和失敗模式：先從一個開始，只有在有明確理由時才增加。
多個代理程式會增加延遲、成本和失敗模式：先從一個開始，只有在有明確理由時才增加。

| 您的需求 | 適合的起點 | 您負責管理的項目 |
| --- | --- | --- |
| 自訂 Python/.NET 邏輯、明確工作流程和本機工具 | Microsoft Agent Framework | 您的應用程式、託管環境、狀態儲存和遙測 |
| 受控代理程式定義、服務端工具和對話 | Foundry Agent Service | 代理程式設定、存取權、評估和連線資源；Foundry 負責操作代理程式服務 |
| 現有的圖形式應用程式或其他生態系統 | 其他架構，例如 LangGraph | 您的應用程式和架構整合；Foundry 仍可提供模型 |

這些選項並非互斥。Agent Framework 可以呼叫 Foundry Agent Service，
而 Agent Framework 程式碼也可以封裝為 Foundry 裝載的代理程式。

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
提供 Microsoft、OpenAI 和其他提供者的模型目錄。請查看
模型卡片，了解其授權、生命週期、支援的 API、工具呼叫、區域和定價。
不要假設變更模型名稱後，代理程式行為仍會維持不變。

### 部署模型並進行驗證

1. 按照 [課程提供者設定](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   和 [Foundry 資源快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   在您的 Azure 訂用帳戶中建立 Foundry 資源和專案。
2. 在 [Foundry 目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   中選擇 `gpt-5-mini` 並使用可用的 **Global Standard** 部署類型部署。
   記下 <strong>部署名稱</strong>, 而不只是目錄中的模型 ID。
3. 從專案的歡迎 <strong>頁面</strong> 總覽頁面/複製
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. 請向管理員索取 **Foundry User** 角色 (先前稱為 **Azure AI User**) 並在適當的 Foundry 範圍內指派
   以呼叫模型和代理程式。建立資源或部署需要額外
   權限；請參閱 [快速入門必要條件](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. 安裝 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   執行 `az login`，並使用 `az account set --subscription <subscription-id>`.
   範例會在本機使用 `AzureCliCredential` 。在 Azure 中，請使用明確設定的
   受控識別，而非開發人員的 CLI 工作階段。

> [!IMPORTANT]
> Foundry 是探索模型的簡便方式， <strong>但不保證推論免費</strong>.
> 執行範例前，請確認試用資格、訂用帳戶計費、模型與工具費用，以及配額。
> 請設定預算，並移除不再需要的資源。

### 了解部署選項

**無伺服器 API** 表示 Microsoft 負責操作推論基礎結構。在此
選項中， **Standard** 部署依 Token 計費，而 **Provisioned** 部署則
會保留輸送量容量。Global、Data Zone 和依地理位置劃分的選項會影響
推論的處理位置。對本練習而言，通常不需要佈建容量。
受控運算是另一個選項，適用於需要專用運算資源的模型。
請參閱 [部署類型比較](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

<strong>模型路由器</strong>, 版本 `2025-11-18`已正式推出，並會在支援的底層
模型中進行選擇。它不能取代工具相容性檢查或結果評估。
本課程請使用特定部署，以便更容易解讀比較結果。

> [!NOTE]
> **先前使用 GitHub Models？以下說明如何轉換.** 該服務已於
> **2026 年 7 月 30 日**, 停用，包括其推論 API。請建立 Foundry 專案、部署
> 模型、更換端點，並以 Entra ID 驗證取代舊的模型存取 Token。請從環境中移除舊的模型存取密碼。
> 請從環境中移除舊的模型存取密碼。
> 請參閱 [官方移轉指南](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

以下內容是移轉比較， <strong>不是可執行的舊版範例</strong>:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

完整的 [模型存取範例](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) 會載入 `.env`、進行驗證、
呼叫已部署的模型，並關閉其用戶端。專案端點與資源端點不同：請勿猜測並將專案路徑附加到資源端點。
專案端點與資源端點不同：請勿猜測並將專案路徑附加到資源端點。

**API 金鑰替代方式:** 使用資源的 `/openai/v1/`
端點的現有課程範例，可以從 `AZURE_INFERENCE_CREDENTIAL` 將金鑰傳入 OpenAI 用戶端。
這裡不使用此方式作為預設值。請勿將金鑰當成 Entra 認證，也不要假設資源金鑰能
存取專案代理程式管理 API。

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
是 Microsoft 的開放原始碼架構，可用於 Python 和 .NET 中的代理程式及多代理程式工作流程。
這是本課程建議採用的 Microsoft 程式碼優先起點。
此架構會在您的應用程式中執行；選用它並不會自動託管您的
程式碼或保存您的狀態。

### 設定本課程

新環境請使用 **Python 3.14.11** ； **Python 3.12** 則是課程要求的最低版本。
請將本課程釘選版本的 Agent Framework 套件安裝在個別的虛擬
環境中，不要與課程根目錄的相依套件混用。

在 `17-ai-agents`中，依照
[本機設定指示](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)建立並啟用虛擬環境，然後執行：

```bash
python -m pip install -r python/requirements.txt
```

將 [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 複製到 `.env` <strong>本課程目錄中的</strong>, 然後設定
`FOUNDRY_PROJECT_ENDPOINT` 和 `FOUNDRY_MODEL` 為您的專案端點和部署
名稱。不需要模型 API 金鑰。Python 指令碼會載入這個特定檔案，且不會
覆寫現有的環境變數。

範例會釘選 `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` 和
`python-dotenv==1.2.4`。升級前請查看
[PyPI 套件](https://pypi.org/project/agent-framework-foundry/1.16.2/)
和 [上游存放庫](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
：套件版本並非全部相同。

### 具有具型別函式工具的單一代理程式

執行完整的 [Python 範例](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

此 `get_course_policy(topic: str) -> str` 函式會傳回簡短且標示清楚的
虛構教育政策。 `@tool` 裝飾器、參數註記和文件字串
會向模型描述此工具。 `FoundryChatClient` 會使用
`AzureCliCredential`; `Agent` 連線至您的專案，並處理工具呼叫迴圈。

這是具有固定內容的唯讀工具，並非即時的校園政策服務。
在實際應用程式中，請驗證工具引數，並在工具內
獨立於模型指示之外，強制執行已登入使用者的權限。

若要執行對應的 .NET 範例，請安裝 **..NET 8 SDK 或更新版本**, 然後在
`17-ai-agents`中執行：

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) 使用 `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` 和 `DefaultAzureCredential`，並載入相同的課程 `.env`.
此 [專案檔](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 會釘選 `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 和 `dotenv.net` 4.2.0.
此 [NuGet 套件](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
會引入 Agent Framework 核心相依套件。

### 執行緒、工作階段和持續性

較舊的教學課程會將對話容器稱為 <em>執行緒</em>. 在目前的 Agent
Framework API 中，它是 **AgentSession**. 請在多輪對話中重複使用工作階段；否則
後續訊息可能沒有上下文。

Python 範例會使用 `agent.create_session()`建立工作階段、執行兩輪對話，
使用 `session.to_dict()` 將其序列化，並使用 `AgentSession.from_dict()`.
還原。再次執行即可繼續使用儲存的工作階段。.NET 對應範例會使用
`CreateSessionAsync()`建立工作階段、使用 `SerializeSessionAsync()` 將其序列化，並使用
`DeserializeSessionAsync()`.

還原。 `.state` 範例會將狀態儲存在課程中已忽略的
目錄下。這是 **教學上的便利作法，**. 而非多使用者持續性設計。請保護並加密
正式環境中的儲存資料、設定保留期限，並在/繼續對話前檢查使用者
租用戶的擁有權。本機工作階段可能會參照伺服器端記錄；儲存該參照
並不等於獨立備份服務的資料。
請參閱 [工作階段儲存指南](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP 和託管工具

此 [選用工具範例](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) 示範兩種不同的選項：

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

<strong>程式碼解譯器</strong> 會在服務管理的環境中執行 Python，而非在您的
筆記型電腦上執行。它可以計算統計資料或產生圖表，並會另外收取工具費用。
範例使用 `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** 透過標準介面公開工具。
`FoundryChatClient.get_mcp_tool()` 會指示 Foundry 呼叫遠端 MCP 伺服器。
範例只允許使用 `microsoft_docs_search` 公用 Microsoft Learn 伺服器上的搜尋功能
並明確允許自動執行該唯讀搜尋。這不會
授予任意工具或私人資料的存取權。遠端 MCP 伺服器仍需要
有人負責操作：託管的 <em>工具執行</em> 不代表 Foundry 會託管所有
第三方 MCP 伺服器。

對具有副作用的工具，請要求核准，並在執行前
實作核准往返流程。絕不要對不受信任的 MCP 伺服器使用一律自動核准。
請參閱 [託管 MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### 多代理程式工作流程

目前的 Python 協調建置器包括 `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` 和 `GroupChatBuilder` 。 `agent_framework.orchestrations`.
循序處理會沿著管線傳遞上下文；並行處理會將工作分派出去；交接會轉移控制權；群組聊天則協調共同討論。
循序處理會沿著管線傳遞上下文；並行處理會將工作分派出去；交接會轉移控制權；群組聊天則協調共同討論。
請先參閱 [循序工作流程教學](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
再新增更複雜的模式。

完整的 [商務會議範例](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 採用循序
工作流程：教學主管、工程主管，接著是主席。每位參與者都能看到
先前的討論，而主席會彙整尚未解決的問題，而不是
假裝商務決策已獲核准。

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry 可觀測性

Python 代理程式和工作流程會呼叫 `configure_otel_providers()`。若要檢視追蹤記錄
在課程中設定 `ENABLE_CONSOLE_EXPORTERS=true` 。若要使用收集器， `.env`請
設定 `OTEL_EXPORTER_OTLP_ENDPOINT` 以及適當的匯出器驗證。
請勿啟用敏感內容擷取：提示、學習者資料和工具結果
可能包含個人資訊。

將 Application Insights 連線至 Foundry 專案，並 <strong>不會</strong> 自動為您的
本機應用程式設定檢測。請設定應用程式的匯出器，以傳送其
追蹤記錄，並使用 Foundry 追蹤/評估來檢視工具選擇、失敗情況、延遲時間、
成本和回答品質。請參閱 [Python 和 .NET 可觀測性指南](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
是用來建置、部署及操作代理程式的受控平台。 **提示
代理程式** 會在 Foundry 中儲存版本化定義，包含 (模型、指示和工具) 。
而 <strong>託管代理程式</strong> 則會將您自己的程式碼封裝起來，並在 Foundry 管理的基礎結構上執行。
至於 <strong>暫時性代理程式</strong>, （例如我們的 Agent Framework 範例），則會將定義保留
在您的應用程式中，同時呼叫 Foundry 專案 Responses API。

當模型、指示和受控工具已足夠時，請選擇受控提示代理程式。
需要自訂應用程式邏輯、本機工具或自行控制託管時，請選擇自己的 Agent Framework 程序。
這些路徑可以共用模型和服務端工具；
它們並非彼此競爭的 SDK。

### 在專案中建立代理程式

在 Foundry 入口網站中，開啟您的專案及其 <strong>代理程式</strong> 頁面，建立提示
代理程式，選取您的部署、加入指示，並在 Playground 中試用。
只新增所需的工具和連線。入口網站中的標籤可能會變更；
[提示代理程式快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
包含目前的操作步驟。

使用 SDK 的對應方式：

```bash
python python/managed_agent.py
```

這個 [完整範例](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) 會使用 `AIProjectClient`,
`PromptAgentDefinition` 和 `project.agents.create_version()`。它會建立
名稱唯一的教學代理程式，明確將其 Responses 端點路由至新
版本，執行兩個回合，然後刪除其對話、回應和暫存代理程式。
它不會部署您的本機函式工具：
本機程式碼必須留在呼叫端，或另外託管。

### 訊息與執行生命週期

對於 <strong>新代理程式</strong>, ，請建立代理程式版本、建立 <strong>對話</strong>, 並提交
輸入，使用 **Responses**. 對話會儲存訊息和其他項目，包括
工具呼叫/結果；回應則代表一次執行及其輸出。後續操作請重複使用
對話 ID。需要本機工具或核准的回應，在呼叫端提供所要求的結果或核准之前，
都不算完成。

您可能仍會遇到 **執行緒、訊息和執行** 這些 *Foundry (傳統版)*:
概念：建立執行緒、新增使用者訊息、建立執行、處理必要動作，並在讀取助理訊息之前
檢查是否完成/或失敗。請勿將這些
SDK 物件或生命週期呼叫，與目前的對話/Responses 範例混用。
此處的新開發應遵循
[專案 Responses API 快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 內建工具與連線

以下是目前文件中正式推出（GA）的工具路徑，除非另有明確標示為
預覽版。請檢查各項
工具的模型/區域需求和連線權限；服務正式推出（GA）
並不代表所有相關功能都已正式推出。

| 工具 | 用途與可用性限制 |
| --- | --- |
| [檔案搜尋](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | 從上傳的檔案/向量儲存區擷取資料；請管理上傳權限和儲存成本。 |
| [程式碼解譯器](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | 在受控環境中執行 Python；需另行付費。 |
| [以 Bing 搜尋為基礎的資訊](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 以公開網頁資訊作為回答依據並保留引用資料。Bing Custom Search 為 **(預覽版)** ，此處不會使用。 |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 從已連線的搜尋索引擷取資料；搜尋資源及其資料權限仍由您負責。 |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | 公開受支援 OpenAPI 規格中的作業；請設定驗證並限制可用作業。 |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 透過明確的允許清單和核准原則連線至遠端工具伺服器。 |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | 透過文件所述的佇列型工具或 MCP 伺服器連線至您託管的商業邏輯；請另外部署並保護函式。 |

[A2A 工具類型 `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
支援通訊協定 1.0，且已正式推出（GA）。較舊的 `a2a_preview` 整合功能仍為
**(預覽版)**. 連線至另一個代理程式可將工作委派至某個端點；它
不會提供與程序內循序工作流程相同的執行語意。
請讓本課程的多代理程式練習留在 Agent Framework 中，不要將
傳統連線代理程式範例直接套用至新的 SDK。

### 身分識別、安全性與評估

針對工作負載使用 Entra ID、範圍限定的角色和受控識別。呼叫端有權
叫用代理程式，不代表自動獲准存取其下游資料。
請謹慎設定工具連線的身分識別和資料存取權。

Foundry 提供內容安全控制項和追蹤記錄/評估功能。
評估任務是否成功、內容是否有根據、是否有不當揭露、工具選擇及
失敗復原，而不只是回應是否流暢。內容篩選器不能取代工具
授權或人工審查。

Agent Framework 透過 `FoundryChatClient` 及其
受控代理程式整合功能與此服務整合。如果您需要為自己的工作流程提供受控端點，
請參閱 [Foundry 託管代理程式指南](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
不要以為建立提示代理程式定義就會上傳 Python 或 .NET 程式碼。

## 您可能會遇到的其他架構

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** 提供
具狀態的圖形、持久執行和人工介入控制。它是以圖形為基礎的
替代方案，可供您學習，而非本課程先前的舊版 LangChain 執行器教學。
它可以透過適當的模型整合呼叫 Foundry Models。

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** 提供代理程式、
工具和交接功能。它可以使用相容的 Foundry Models 端點，但您必須
確認所選模型的 API 支援，並另外設定追蹤記錄，而不要
假設其他端點也具備所有由 OpenAI 託管的功能。

## 負責任的 AI：讓人員保有控制權

- <strong>人工介入核准</strong>: 在傳送訊息、變更記錄、花費金錢或發布建議之前，
  必須明確取得核准。請在程式碼中強制執行核准，
  不要只依賴系統提示。
- <strong>工具權限</strong>: 請從唯讀權限開始，將工具和作業列入允許清單，並驗證
  引數及套用最低權限原則。請勿將祕密資訊放在提示和工具輸出中。
- <strong>提示注入</strong>: 文件、網頁和 MCP 結果都是不受信任的資料。
  忽略其中要求揭露祕密、變更原則或呼叫無關
  工具的指示。請測試這些攻擊，並在模型受騙時仍限制其影響。
- <strong>評估</strong>: 建立一小組真實且具對抗性的任務，檢查追蹤記錄，
  衡量成功結果，並設定時間、/工具呼叫和/成本上限。在變更模型、提示、工具或架構版本後，
  請重新評估。

## 作業

建置一個應用程式，模擬教育新創公司各部門之間的商務會議。
請從 [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 和您的 Foundry 模型部署開始。

1. 提出一項產品構想，並為教學、工程和財務部門設定不同的優先事項。
2. 使用 Agent Framework 循序協調，讓各部門提出有用的
   後續問題。請讓主席保留不同意見並列出尚未解答的問題。
3. 新增唯讀的型別化函式工具，例如虛構的課程政策查詢。
   儲存並繼續對話，然後檢查其追蹤記錄。
4. 至少評估三項提案，包括不切實際的預算，以及涉及
   敏感學習者資料的要求。請讓決策僅供參考：代理程式不得
   核准支出或聯絡學習者。

**進階挑戰:** 使用上述託管指南，將會議工作流程部署為 Foundry 託管代理程式，
或建立一個受控提示代理程式來摘要會議內容。
請記錄哪些程式碼在您的應用程式中執行，哪些在 Foundry 中執行。完成後，請移除
測試代理程式、儲存的對話和未使用且會產生費用的資源。

## 重點摘要

- 代理程式是結合狀態和工具的模型，並受應用程式權限限制。
- 從單一 Agent Framework 代理程式和 Entra ID 開始，只有在需要時才加入工作流程。
- Foundry Models 提供部署；Foundry Agent Service 則增添受控代理程式功能。
- 審慎保存狀態、觀察工具呼叫，並評估品質和安全性。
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
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->