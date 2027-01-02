[![Mô hình mã nguồn mở](../../../translated_images/vi/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# Tinh chỉnh LLM

Việc sử dụng các mô hình ngôn ngữ lớn để xây dựng ứng dụng AI tạo sinh đi kèm những thách thức mới. Một vấn đề then chốt là đảm bảo chất lượng phản hồi (độ chính xác và mức độ liên quan) của nội dung do mô hình tạo ra cho một yêu cầu cụ thể của người dùng. Trong các bài học trước, chúng ta đã thảo luận về những kỹ thuật như thiết kế prompt và tạo sinh tăng cường truy xuất nhằm giải quyết vấn đề bằng cách _điều chỉnh đầu vào prompt_ cho mô hình hiện có.

Trong bài học hôm nay, chúng ta sẽ tìm hiểu kỹ thuật thứ ba, đó là **tinh chỉnh**, nhằm giải quyết thách thức bằng cách _huấn luyện lại chính mô hình_ với dữ liệu bổ sung. Hãy cùng tìm hiểu chi tiết.

## Mục tiêu học tập

Bài học này giới thiệu khái niệm tinh chỉnh các mô hình ngôn ngữ đã được huấn luyện trước, tìm hiểu lợi ích và thách thức của phương pháp này, đồng thời hướng dẫn thời điểm và cách sử dụng tinh chỉnh để cải thiện hiệu suất của các mô hình AI tạo sinh.

Kết thúc bài học này, bạn sẽ có thể trả lời các câu hỏi sau:

- Tinh chỉnh mô hình ngôn ngữ là gì?
- Khi nào và vì sao tinh chỉnh hữu ích?
- Tôi có thể tinh chỉnh mô hình đã được huấn luyện trước như thế nào?
- Những hạn chế của việc tinh chỉnh là gì?

Sẵn sàng chưa? Bắt đầu thôi.

## Hướng dẫn minh họa

Bạn muốn có cái nhìn tổng quan về nội dung sẽ học trước khi đi sâu vào chi tiết? Hãy xem hướng dẫn minh họa này, mô tả hành trình học tập của bài học — từ việc nắm các khái niệm cốt lõi và lý do cần tinh chỉnh, đến tìm hiểu quy trình và các phương pháp tốt nhất để thực hiện tác vụ tinh chỉnh. Đây là một chủ đề rất thú vị để khám phá, vì vậy đừng quên xem trang [Tài nguyên](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) để tìm thêm liên kết hỗ trợ hành trình tự học của bạn!

![Hướng dẫn minh họa về tinh chỉnh mô hình ngôn ngữ](../../../translated_images/vi/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Tinh chỉnh mô hình ngôn ngữ là gì?

Theo định nghĩa, các mô hình ngôn ngữ lớn được _huấn luyện trước_ trên lượng lớn văn bản lấy từ nhiều nguồn đa dạng, bao gồm cả Internet. Như đã tìm hiểu trong các bài học trước, chúng ta cần những kỹ thuật như _thiết kế prompt_ và _tạo sinh tăng cường truy xuất_ để cải thiện chất lượng phản hồi của mô hình trước câu hỏi của người dùng (“prompt”).

Một kỹ thuật thiết kế prompt phổ biến là hướng dẫn thêm cho mô hình về phản hồi mong đợi bằng cách cung cấp _chỉ dẫn_ (hướng dẫn rõ ràng) hoặc _đưa ra một vài ví dụ_ (hướng dẫn ngầm). Kỹ thuật này được gọi là _học với ít ví dụ_ nhưng có hai hạn chế:

- Giới hạn token của mô hình có thể hạn chế số lượng ví dụ bạn có thể đưa vào, làm giảm hiệu quả.
- Chi phí token của mô hình có thể khiến việc thêm ví dụ vào mọi prompt trở nên tốn kém và giảm tính linh hoạt.

Tinh chỉnh là một thực hành phổ biến trong các hệ thống học máy, trong đó chúng ta lấy một mô hình đã được huấn luyện trước và huấn luyện lại bằng dữ liệu mới để cải thiện hiệu suất của mô hình trong một tác vụ cụ thể. Trong bối cảnh mô hình ngôn ngữ, chúng ta có thể tinh chỉnh mô hình đã được huấn luyện trước _bằng một tập hợp ví dụ được tuyển chọn cho một tác vụ hoặc lĩnh vực ứng dụng cụ thể_ để tạo ra một **mô hình tùy chỉnh** có thể chính xác và phù hợp hơn với tác vụ hoặc lĩnh vực cụ thể đó. Một lợi ích phụ của việc tinh chỉnh là nó cũng có thể giảm số lượng ví dụ cần dùng khi học với ít ví dụ — qua đó giảm mức sử dụng token và các chi phí liên quan.

## Khi nào và vì sao nên tinh chỉnh mô hình?

Trong _bối cảnh_ này, khi nói về tinh chỉnh, chúng ta đang đề cập đến phương pháp tinh chỉnh có **giám sát** trong đó việc huấn luyện lại được thực hiện bằng cách **bổ sung dữ liệu mới** không có trong tập dữ liệu huấn luyện ban đầu. Phương pháp này khác với tinh chỉnh không giám sát, trong đó mô hình được huấn luyện lại trên dữ liệu ban đầu nhưng với các siêu tham số khác.

Điều quan trọng cần nhớ là tinh chỉnh là một kỹ thuật nâng cao, đòi hỏi trình độ chuyên môn nhất định để đạt được kết quả mong muốn. Nếu thực hiện không đúng cách, phương pháp này có thể không mang lại cải thiện như kỳ vọng, thậm chí còn làm giảm hiệu suất của mô hình trong lĩnh vực mục tiêu.

Vì vậy, trước khi tìm hiểu “cách” tinh chỉnh mô hình ngôn ngữ, bạn cần biết “vì sao” nên chọn hướng đi này và “khi nào” nên bắt đầu tinh chỉnh. Hãy bắt đầu bằng cách tự hỏi những câu sau:

- **Trường hợp sử dụng**: Trường hợp _sử dụng_ của bạn khi tinh chỉnh là gì? Bạn muốn cải thiện khía cạnh nào của mô hình đã được huấn luyện trước hiện tại?
- **Phương án thay thế**: Bạn đã thử _các kỹ thuật khác_ để đạt được kết quả mong muốn chưa? Hãy dùng chúng để tạo cơ sở so sánh.
  - Thiết kế prompt: Thử các kỹ thuật như prompting với ít ví dụ, sử dụng những ví dụ về phản hồi phù hợp với prompt. Đánh giá chất lượng phản hồi.
  - Tạo sinh tăng cường truy xuất: Thử bổ sung vào prompt kết quả truy xuất từ dữ liệu của bạn bằng cách tìm kiếm. Đánh giá chất lượng phản hồi.
- **Chi phí**: Bạn đã xác định chi phí tinh chỉnh chưa?
  - Khả năng tinh chỉnh — mô hình đã được huấn luyện trước có sẵn để tinh chỉnh không?
  - Công sức — cần để chuẩn bị dữ liệu huấn luyện, đánh giá và tinh chỉnh mô hình.
  - Tính toán — cần để chạy các tác vụ tinh chỉnh và triển khai mô hình đã tinh chỉnh.
  - Dữ liệu — có đủ ví dụ chất lượng để tạo tác động thông qua tinh chỉnh không?
- **Lợi ích**: Bạn đã xác nhận lợi ích của việc tinh chỉnh chưa?
  - Chất lượng — mô hình đã tinh chỉnh có vượt trội hơn mô hình cơ sở không?
  - Chi phí — việc này có giảm mức sử dụng token nhờ đơn giản hóa prompt không?
  - Khả năng mở rộng — bạn có thể sử dụng lại mô hình cơ sở cho các lĩnh vực mới không?

Trả lời những câu hỏi này sẽ giúp bạn quyết định liệu tinh chỉnh có phải là phương pháp phù hợp cho trường hợp sử dụng của mình hay không. Lý tưởng nhất, chỉ nên chọn phương pháp này nếu lợi ích lớn hơn chi phí. Khi đã quyết định tiếp tục, đã đến lúc suy nghĩ về _cách_ tinh chỉnh mô hình đã được huấn luyện trước.

Bạn muốn hiểu thêm về quy trình ra quyết định? Hãy xem [Có nên tinh chỉnh hay không](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Làm thế nào để tinh chỉnh mô hình đã được huấn luyện trước?

Để tinh chỉnh một mô hình đã được huấn luyện trước, bạn cần có:

- một mô hình đã được huấn luyện trước để tinh chỉnh
- một tập dữ liệu để dùng cho việc tinh chỉnh
- một môi trường huấn luyện để chạy tác vụ tinh chỉnh
- một môi trường lưu trữ để triển khai mô hình đã tinh chỉnh

## Tinh chỉnh trên Microsoft Foundry

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) là nơi bạn tinh chỉnh, triển khai và quản lý các mô hình tùy chỉnh trên Azure hiện nay (nền tảng này hợp nhất những chức năng trước đây thuộc Azure OpenAI Studio và Azure AI Studio). Trước khi bắt đầu một tác vụ, bạn nên hiểu những lựa chọn Foundry cung cấp và các phương pháp tốt nhất mà nền tảng khuyến nghị. Bên dưới, Foundry sử dụng **LoRA (điều chỉnh hạng thấp)** để tinh chỉnh mô hình hiệu quả, giúp quá trình huấn luyện nhanh và tiết kiệm hơn so với huấn luyện lại mọi trọng số.

### Bước 1: Chọn kỹ thuật huấn luyện

Foundry hỗ trợ ba kỹ thuật tinh chỉnh. **Hãy bắt đầu với SFT** — kỹ thuật này đáp ứng nhiều tình huống nhất.

| Kỹ thuật | Cách thức hoạt động | Khi nào nên dùng |
| --- | --- | --- |
| **Tinh chỉnh có giám sát (SFT)** | Huấn luyện trên các cặp ví dụ đầu vào/và đầu ra để mô hình học cách tạo ra phản hồi bạn mong muốn. | Lựa chọn mặc định cho hầu hết tác vụ: chuyên biệt hóa theo lĩnh vực, hiệu suất tác vụ, phong cách và giọng điệu, làm theo chỉ dẫn, và thích ứng ngôn ngữ. |
| **Tối ưu hóa sở thích trực tiếp (DPO)** | Học từ các cặp phản hồi _được ưu tiên và không được ưu tiên_ để điều chỉnh đầu ra theo sở thích của con người. | Cải thiện chất lượng, độ an toàn và mức độ phù hợp của phản hồi khi bạn có phản hồi so sánh. |
| **Tinh chỉnh tăng cường (RFT)** | Sử dụng tín hiệu phần thưởng từ _bộ đánh giá_ để tối ưu hóa các hành vi phức tạp bằng học tăng cường. | Các lĩnh vực có mục tiêu rõ ràng và đòi hỏi suy luận cao (toán học, hóa học, vật lý) với đáp án đúng và/sai rõ ràng. Đòi hỏi chuyên môn ML cao hơn. |

### Bước 2: Chọn cấp huấn luyện

Foundry cho phép bạn chọn cách thức và nơi chạy quá trình huấn luyện:

- **Tiêu chuẩn** — huấn luyện trong khu vực của tài nguyên và đảm bảo dữ liệu được lưu trú tại đó. Dùng khi dữ liệu phải ở lại một khu vực cụ thể.
- **Toàn cầu** — xếp hàng chờ rẻ và nhanh hơn nhờ sử dụng dung lượng bên ngoài khu vực của bạn (dữ liệu và trọng số được sao chép đến khu vực huấn luyện). Đây là lựa chọn mặc định phù hợp khi không bắt buộc lưu trú dữ liệu tại một khu vực.
- **Nhà phát triển** — chi phí thấp nhất, sử dụng dung lượng nhàn rỗi và không có cam kết/SLA về độ trễ (các tác vụ có thể bị tạm dừng và tiếp tục lại). Lý tưởng cho việc thử nghiệm.

### Bước 3: Chọn mô hình cơ sở

> **Trở ngại về vòng đời (đã kiểm tra ngày 11 tháng 12 năm 2026):** Bài tập `gpt-4.1-mini` SFT chưa được chứng nhận sau ngày **11 tháng 6 năm 2027**. Azure tách riêng thời điểm ngừng huấn luyện (không sớm hơn **ngày 14 tháng 4 năm 2027** đối với khách hàng hiện tại) với thời điểm ngừng triển khai mô hình đã tinh chỉnh (**ngày 14 tháng 10 năm 2027**). Dịch vụ tự phục vụ tinh chỉnh trực tiếp của OpenAI sẽ ngừng hoạt động vào ngày **15 tháng 12 năm 2026**. Hãy giữ nguyên mục tiêu học tập SFT: mô hình hỗ trợ suy luận hoặc tinh chỉnh tăng cường không tự động thay thế được SFT. Hãy kiểm tra [đánh giá vòng đời của nhà cung cấp](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) trước khi bắt đầu tác vụ.

Bảng [hỗ trợ huấn luyện hiện tại](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) liệt kê hỗ trợ SFT, DPO và RFT theo từng mô hình. Hỗ trợ huấn luyện khác với hỗ trợ phục vụ kết quả: ngày ngừng hoạt động của mô hình suy luận không phải là cam kết về huấn luyện.

Mô hình `gpt-oss-20b` của OpenAI là một hướng chuyển đổi SFT khả thi, nhưng chưa được xác nhận là phương án thay thế. Foundry mô tả Managed Training với Data zone hoặc Global training và triển khai phi máy chủ Global Standard **duy nhất**; ; bạn không cần cấp phát GPU huấn luyện. Tuy nhiên, lịch trình ngừng hoạt động đã kiểm tra không xác nhận thời hạn huấn luyện và phục vụ mô hình đã tinh chỉnh này đến ngày **11 tháng 6 năm 2027**. Ngày của dịch vụ `gpt-oss-120b` suy luận không áp dụng cho `gpt-oss-20b`.

Trước khi chuyển đổi sổ tay, người bảo trì cần xác nhận thời hạn vòng đời đó, tài nguyên và khu vực huấn luyện đủ điều kiện, quyền truy cập vào mô hình đã chọn, cùng ngân sách cho huấn luyện và phục vụ. Hướng dẫn [Python về SFT](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) mô tả API tải lên và tạo tác vụ v1 của Azure. Việc chuyển đổi cũng cần có bước triển khai riêng trước khi suy luận; ID mô hình đã tinh chỉnh trực tiếp của OpenAI không phải tên triển khai Azure. Hãy giữ trạng thái bài tập hiện tại là bị chặn cho đến khi hoàn tất các bước kiểm tra này, thay vì âm thầm đổi SFT thành RFT.

> Foundry cung cấp hai phương thức: **phi máy chủ** (tính phí theo mức sử dụng, không cần quản lý hạn ngạch GPU, hỗ trợ OpenAI và một số mô hình được chọn) và **tính toán được quản lý** (máy ảo do bạn cung cấp thông qua Azure Machine Learning, hỗ trợ dải mô hình rộng nhất). Hầu hết mọi người nên bắt đầu với phương thức phi máy chủ.

### Các phương pháp tốt nhất của Foundry

- **Trước tiên, lập đường cơ sở.** Đo lường mô hình cơ sở bằng thiết kế prompt và RAG _trước khi_ tinh chỉnh, để bạn có thể chứng minh mức cải thiện.
- **Bắt đầu nhỏ rồi mở rộng.** Bắt đầu với 50–100 ví dụ chất lượng cao để xác thực phương pháp, sau đó tăng lên hơn 500 ví dụ cho môi trường sản xuất. Chất lượng quan trọng hơn số lượng — hãy loại bỏ các ví dụ chất lượng thấp.
- **Định dạng dữ liệu chính xác.** Các tệp huấn luyện và xác thực phải ở định dạng JSONL, mã hóa UTF-8 **có BOM**, và nhỏ hơn 512 MB, sử dụng định dạng thông điệp chat-completions. Luôn thêm tệp xác thực để theo dõi hiện tượng quá khớp.
- **Giữ nguyên system prompt của hệ thống huấn luyện khi suy luận.** Sử dụng cùng thông điệp system khi gọi mô hình như thông điệp đã dùng trong quá trình huấn luyện.
- **Đánh giá các checkpoint — đừng triển khai mù quáng checkpoint cuối cùng.** Foundry giữ lại ba epoch cuối làm checkpoint có thể triển khai; hãy chọn checkpoint có khả năng khái quát hóa tốt nhất bằng cách theo dõi `train_loss` / `valid_loss` và độ chính xác token.
- **Đo lường chi phí token cùng với chất lượng** khi so sánh mô hình đã tinh chỉnh với mô hình cơ sở.
- **Lặp lại bằng cách tinh chỉnh liên tục.** Bạn có thể tinh chỉnh mô hình đã được tinh chỉnh bằng dữ liệu mới (được hỗ trợ cho các mô hình OpenAI).
- **Lưu ý chi phí lưu trữ.** Mô hình tùy chỉnh đã triển khai được tính phí theo giờ, và bản triển khai không hoạt động sẽ bị xóa sau 15 ngày — hãy dọn dẹp những gì bạn không cần.

Thực hiện hướng dẫn từ đầu đến cuối trong [Tùy chỉnh mô hình bằng tinh chỉnh](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst)và xem hướng dẫn về [DPO](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) và [RFT](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) khi bạn sẵn sàng tìm hiểu các kỹ thuật khác.

## Tinh chỉnh trong thực tế

Các tài nguyên sau minh họa quy trình tinh chỉnh bằng những tập dữ liệu được tuyển chọn. Trước khi bắt đầu tác vụ có tính phí, hãy đối chiếu mô hình và dịch vụ lưu trữ trong từng hướng dẫn với đánh giá vòng đời ở trên. Bạn cần có tài khoản của nhà cung cấp cụ thể, cùng quyền truy cập vào mô hình và tập dữ liệu liên quan.

| Nhà cung cấp     | Hướng dẫn                                                                                                                                                                       | Mô tả                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [Cách tinh chỉnh mô hình chat](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Tìm hiểu cách tinh chỉnh một mô hình chat OpenAI gần đây cho một lĩnh vực cụ thể, chẳng hạn như (“trợ lý công thức nấu ăn”) bằng cách chuẩn bị dữ liệu huấn luyện, chạy tác vụ tinh chỉnh và sử dụng mô hình đã tinh chỉnh để suy luận.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Tùy chỉnh mô hình bằng tinh chỉnh](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Tìm hiểu cách tinh chỉnh một mô hình hiện được hỗ trợ, chẳng hạn như `gpt-4.1-mini` **trên Azure** với Microsoft Foundry: chuẩn bị và tải dữ liệu huấn luyện cùng dữ liệu xác thực lên, chạy tác vụ tinh chỉnh, sau đó triển khai và sử dụng mô hình mới.                                                                                                                                                                                                                                                                 |
| Hugging Face | [Tinh chỉnh LLM bằng Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Bài đăng blog này hướng dẫn bạn cách tinh chỉnh một _LLM mã nguồn mở_ (ví dụ: `CodeLlama 7B`) bằng cách sử dụng thư viện [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) và [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) cùng các [tập dữ liệu](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) trên Hugging Face. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [Tinh chỉnh LLM bằng AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (hoặc AutoTrain Advanced) là thư viện python do Hugging Face phát triển, cho phép tinh chỉnh nhiều tác vụ khác nhau, bao gồm cả tinh chỉnh LLM. AutoTrain là giải pháp không cần viết mã; bạn có thể thực hiện tinh chỉnh trên đám mây của riêng mình, trên Hugging Face Spaces hoặc cục bộ. Công cụ này hỗ trợ giao diện GUI trên web, CLI và huấn luyện thông qua các tệp cấu hình yaml.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [Tinh chỉnh LLM bằng Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth là framework mã nguồn mở hỗ trợ tinh chỉnh LLM và học tăng cường ((RL)). Unsloth đơn giản hóa việc huấn luyện, đánh giá và triển khai cục bộ với các [notebook](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). Công cụ này cũng hỗ trợ chuyển văn bản thành giọng nói ((TTS)), các mô hình BERT và đa phương thức. Để bắt đầu, hãy đọc hướng dẫn từng bước [Hướng dẫn tinh chỉnh LLM](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Bài tập

Hãy chọn một trong các hướng dẫn ở trên và thực hiện theo. _Chúng tôi có thể tạo lại một phiên bản của các hướng dẫn này trong Jupyter Notebooks thuộc repo này chỉ để tham khảo. Vui lòng truy cập trực tiếp các nguồn ban đầu để xem phiên bản mới nhất_.

## Làm tốt lắm! Tiếp tục học tập.

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập học tập về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh của bạn!

Xin chúc mừng!! Bạn đã hoàn thành bài học cuối cùng trong chuỗi v2 của khóa học này! Đừng ngừng học hỏi và xây dựng. \*\*Hãy xem [TÀI NGUYÊN](RESOURCES.md?WT.mc_id=academic-105485-koreyst) để xem danh sách các đề xuất bổ sung dành riêng cho chủ đề này.

Chuỗi bài học v1 của chúng tôi cũng đã được cập nhật với nhiều bài tập và khái niệm hơn. Vì vậy, hãy dành chút thời gian ôn lại kiến thức — và vui lòng [chia sẻ câu hỏi và phản hồi của bạn](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) để giúp chúng tôi cải thiện những bài học này cho cộng đồng.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->