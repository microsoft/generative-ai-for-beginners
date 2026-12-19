# Xây dựng ứng dụng AI ít mã

[![Xây dựng ứng dụng AI ít mã](../../../translated_images/vi/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(Nhấp vào hình ảnh phía trên để xem video bài học này)_

## Giới thiệu

Giờ đây, khi đã học cách xây dựng ứng dụng tạo hình ảnh, hãy cùng tìm hiểu về phát triển ít mã. AI tạo sinh có thể được sử dụng trong nhiều lĩnh vực khác nhau, bao gồm cả phát triển ít mã. Vậy phát triển ít mã là gì và làm thế nào để bổ sung AI vào đó?

Việc xây dựng ứng dụng và giải pháp đã trở nên dễ dàng hơn đối với cả nhà phát triển truyền thống lẫn người không chuyên nhờ sử dụng các nền tảng phát triển ít mã. Các nền tảng phát triển ít mã cho phép bạn xây dựng ứng dụng và giải pháp mà không cần hoặc chỉ cần rất ít mã. Điều này được thực hiện bằng cách cung cấp môi trường phát triển trực quan, cho phép bạn kéo thả các thành phần để xây dựng ứng dụng và giải pháp. Nhờ đó, bạn có thể xây dựng ứng dụng và giải pháp nhanh hơn với ít tài nguyên hơn. Trong bài học này, chúng ta sẽ tìm hiểu chuyên sâu cách sử dụng phát triển ít mã và cách nâng cao hoạt động phát triển ít mã bằng AI thông qua Power Platform.

Power Platform mang đến cho các tổ chức cơ hội trao quyền cho các nhóm tự xây dựng giải pháp trong môi trường trực quan, ít mã hoặc không cần mã. Môi trường này giúp đơn giản hóa quá trình xây dựng giải pháp. Với Power Platform, bạn có thể xây dựng giải pháp trong vài ngày hoặc vài tuần thay vì vài tháng hoặc vài năm. Power Platform gồm năm sản phẩm chính: Power Apps, Power Automate, Power BI, Power Pages và Copilot Studio.

Bài học này bao gồm:

- Giới thiệu về AI tạo sinh trong Power Platform
- Giới thiệu về Copilot và cách sử dụng
- Sử dụng AI tạo sinh để xây dựng ứng dụng và luồng trong Power Platform
- Tìm hiểu các mô hình AI trong Power Platform với AI Builder
- Xây dựng tác tử thông minh bằng Microsoft Copilot Studio

## Mục tiêu học tập

Kết thúc bài học này, bạn sẽ có thể:

- Hiểu cách Copilot hoạt động trong Power Platform.

- Xây dựng ứng dụng theo dõi bài tập của học sinh cho công ty khởi nghiệp giáo dục của chúng ta.

- Xây dựng luồng xử lý hóa đơn sử dụng AI để trích xuất thông tin từ hóa đơn.

- Áp dụng các phương pháp hay nhất khi sử dụng mô hình AI Tạo văn bản bằng GPT.

- Hiểu Microsoft Copilot Studio là gì và cách sử dụng công cụ này để xây dựng tác tử thông minh.

Các công cụ và công nghệ bạn sẽ sử dụng trong bài học này là:

- **Power Apps**, dành cho ứng dụng Theo dõi bài tập của học sinh, cung cấp môi trường phát triển ít mã để xây dựng ứng dụng theo dõi, quản lý và tương tác với dữ liệu.

- **Dataverse**, để lưu trữ dữ liệu cho ứng dụng Theo dõi bài tập của học sinh. Dataverse cung cấp nền tảng dữ liệu ít mã để lưu trữ dữ liệu của ứng dụng.

- **Power Automate**, dành cho luồng Xử lý hóa đơn, cung cấp môi trường phát triển ít mã để xây dựng quy trình làm việc tự động hóa quá trình xử lý hóa đơn.

- **AI Builder**, dành cho mô hình AI Xử lý hóa đơn, trong đó bạn sẽ sử dụng các mô hình AI dựng sẵn để xử lý hóa đơn cho công ty khởi nghiệp của chúng ta.

## AI tạo sinh trong Power Platform

Nâng cao hoạt động phát triển ít mã và xây dựng ứng dụng bằng AI tạo sinh là một lĩnh vực trọng tâm của Power Platform. Mục tiêu là giúp mọi người xây dựng ứng dụng, trang web, bảng điều khiển tích hợp AI và tự động hóa quy trình bằng AI, _mà không cần chuyên môn về khoa học dữ liệu_. Mục tiêu này đạt được bằng cách tích hợp AI tạo sinh vào trải nghiệm phát triển ít mã trong Power Platform dưới hình thức Copilot và AI Builder.

### Cách thức hoạt động?

Copilot là trợ lý AI cho phép bạn xây dựng giải pháp Power Platform bằng cách mô tả các yêu cầu thông qua một loạt bước hội thoại bằng ngôn ngữ tự nhiên. Ví dụ, bạn có thể yêu cầu trợ lý AI nêu rõ các trường mà ứng dụng sẽ sử dụng; trợ lý sẽ tạo cả ứng dụng lẫn mô hình dữ liệu nền tảng. Hoặc bạn có thể chỉ định cách thiết lập luồng trong Power Automate.

Bạn có thể sử dụng các chức năng do Copilot hỗ trợ như một tính năng trong màn hình ứng dụng, giúp người dùng khám phá thông tin chuyên sâu thông qua tương tác hội thoại.

AI Builder là khả năng AI ít mã có sẵn trong Power Platform, cho phép bạn sử dụng các mô hình AI để tự động hóa quy trình và dự đoán kết quả. Với AI Builder, bạn có thể đưa AI vào các ứng dụng và luồng kết nối với dữ liệu trong Dataverse hoặc nhiều nguồn dữ liệu đám mây khác nhau, chẳng hạn như SharePoint, OneDrive hoặc Azure.

Copilot có trong tất cả sản phẩm Power Platform: Power Apps, Power Automate, Power BI, Power Pages và Copilot Studio (trước đây là Power Virtual Agents). AI Builder có trong Power Apps và Power Automate. Trong bài học này, chúng ta sẽ tập trung vào cách sử dụng Copilot và AI Builder trong Power Apps và Power Automate để xây dựng giải pháp cho công ty khởi nghiệp giáo dục của chúng ta.

### Copilot trong Power Apps

Là một phần của Power Platform, Power Apps cung cấp môi trường phát triển ít mã để xây dựng ứng dụng theo dõi, quản lý và tương tác với dữ liệu. Đây là bộ dịch vụ phát triển ứng dụng với nền tảng dữ liệu có khả năng mở rộng và khả năng kết nối với các dịch vụ đám mây cũng như dữ liệu tại chỗ. Power Apps cho phép bạn xây dựng ứng dụng chạy trên trình duyệt, máy tính bảng và điện thoại, đồng thời có thể chia sẻ với đồng nghiệp. Power Apps giúp người dùng dễ dàng bắt đầu phát triển ứng dụng nhờ giao diện đơn giản, để mọi người dùng nghiệp vụ hoặc nhà phát triển chuyên nghiệp đều có thể xây dựng ứng dụng tùy chỉnh. Trải nghiệm phát triển ứng dụng cũng được nâng cao nhờ AI tạo sinh thông qua Copilot.

Tính năng trợ lý AI Copilot trong Power Apps cho phép bạn mô tả loại ứng dụng cần xây dựng và thông tin bạn muốn ứng dụng theo dõi, thu thập hoặc hiển thị. Sau đó, Copilot tạo một ứng dụng Canvas thích ứng dựa trên mô tả của bạn. Bạn có thể tùy chỉnh ứng dụng để đáp ứng nhu cầu của mình. AI Copilot cũng tạo và đề xuất một bảng Dataverse với các trường cần thiết để lưu trữ dữ liệu bạn muốn theo dõi cùng một số dữ liệu mẫu. Trong phần sau của bài học này, chúng ta sẽ tìm hiểu Dataverse là gì và cách sử dụng nền tảng này trong Power Apps. Sau đó, bạn có thể tùy chỉnh bảng để đáp ứng nhu cầu của mình bằng tính năng trợ lý AI Copilot thông qua các bước hội thoại. Tính năng này có sẵn ngay trên màn hình chính của Power Apps.

### Copilot trong Power Automate

Là một phần của Power Platform, Power Automate cho phép người dùng tạo quy trình làm việc tự động giữa các ứng dụng và dịch vụ. Công cụ này giúp tự động hóa các quy trình nghiệp vụ lặp đi lặp lại, chẳng hạn như giao tiếp, thu thập dữ liệu và phê duyệt quyết định. Giao diện đơn giản cho phép người dùng ở mọi trình độ kỹ thuật, (từ người mới bắt đầu đến nhà phát triển dày dạn kinh nghiệm,) tự động hóa các tác vụ công việc. Trải nghiệm phát triển quy trình làm việc cũng được nâng cao nhờ AI tạo sinh thông qua Copilot.

Tính năng trợ lý AI Copilot trong Power Automate cho phép bạn mô tả loại luồng cần tạo và các hành động mà luồng cần thực hiện. Sau đó, Copilot tạo luồng dựa trên mô tả của bạn. Bạn có thể tùy chỉnh luồng để đáp ứng nhu cầu của mình. AI Copilot cũng tạo và đề xuất các hành động cần thực hiện để hoàn thành tác vụ bạn muốn tự động hóa. Trong phần sau của bài học này, chúng ta sẽ tìm hiểu luồng là gì và cách sử dụng chúng trong Power Automate. Sau đó, bạn có thể tùy chỉnh các hành động để đáp ứng nhu cầu của mình bằng tính năng trợ lý AI Copilot thông qua các bước hội thoại. Tính năng này có sẵn ngay trên màn hình chính của Power Automate.

## Xây dựng tác tử thông minh bằng Microsoft Copilot Studio

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (trước đây là Power Virtual Agents) là sản phẩm ít mã của Power Platform, dùng để xây dựng **tác tử AI** — những copilot hội thoại có thể trả lời câu hỏi, thực hiện hành động và tự động hóa tác vụ thay cho người dùng. Cũng như các sản phẩm khác của Power Platform, bạn xây dựng những tác tử này trong môi trường trực quan ưu tiên ngôn ngữ tự nhiên: bạn mô tả việc mình muốn tác tử thực hiện, và Copilot Studio giúp tạo khung cho chỉ dẫn, kiến thức và hành động của tác tử.

Với công ty khởi nghiệp giáo dục của chúng ta, bạn có thể xây dựng một tác tử trả lời câu hỏi của học sinh về khóa học, kiểm tra hạn nộp bài tập và thậm chí gửi email cho giảng viên — tất cả mà không cần viết mã.

Dưới đây là một số khả năng mới nhất giúp Copilot Studio trở nên mạnh mẽ:

- **Tạo câu trả lời từ kiến thức của bạn**. Thay vì tự soạn thủ công mọi cuộc hội thoại, bạn có thể kết nối **các nguồn kiến thức** — trang web công khai, SharePoint, OneDrive, Dataverse, tệp đã tải lên hoặc dữ liệu doanh nghiệp thông qua trình kết nối — để tác tử tạo câu trả lời dựa trên những nguồn đó.

- **Điều phối tạo sinh**. Thay vì dựa vào các cụm từ kích hoạt cứng nhắc, tác tử sử dụng AI để hiểu yêu cầu và linh hoạt quyết định cần kết hợp kiến thức, chủ đề và hành động nào để đáp ứng yêu cầu, bao gồm cả việc nối tiếp nhiều bước.

- **Hành động và trình kết nối**. Tác tử có thể *thực hiện* các việc, chứ không chỉ trò chuyện. Bạn có thể cấp cho tác tử các hành động được hỗ trợ bởi hơn 1.500 trình kết nối Power Platform dựng sẵn, luồng Power Automate, API REST tùy chỉnh, lời nhắc hoặc máy chủ **Model Context Protocol (MCP)** .

- **Tác tử tự chủ**. Tác tử không chỉ giới hạn ở việc phản hồi trong cửa sổ trò chuyện. Bạn có thể xây dựng **tác tử tự chủ** được kích hoạt bởi các sự kiện — chẳng hạn như email mới, bản ghi mới trong Dataverse hoặc tệp được tải lên — rồi hoạt động ở chế độ nền để hoàn thành tác vụ.

- **Điều phối nhiều tác tử**. Tác tử có thể gọi các tác tử khác. Tác tử Copilot Studio có thể chuyển giao công việc cho hoặc được mở rộng bởi các tác tử khác, bao gồm tác tử được phát hành lên Microsoft 365 Copilot và tác tử được xây dựng trong Microsoft Foundry.

- **Lựa chọn mô hình**. Ngoài các mô hình tích hợp sẵn, bạn có thể sử dụng các mô hình từ danh mục mô hình Microsoft Foundry để tùy chỉnh cách tác tử suy luận và phản hồi.

- **Phát hành ở mọi nơi**. Sau khi được xây dựng, tác tử có thể được phát hành lên nhiều kênh — Microsoft Teams, Microsoft 365 Copilot, trang web hoặc ứng dụng tùy chỉnh, cùng nhiều kênh khác — với các tính năng bảo mật, xác thực và phân tích được quản lý thông qua trải nghiệm quản trị Power Platform.

Bạn có thể bắt đầu xây dựng tác tử đầu tiên tại [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) và tìm hiểu thêm trong [tài liệu về Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Bài tập: Quản lý bài tập của học sinh và hóa đơn cho công ty khởi nghiệp bằng Copilot

Công ty khởi nghiệp của chúng ta cung cấp các khóa học trực tuyến cho học sinh. Công ty đã phát triển nhanh chóng và hiện gặp khó khăn trong việc đáp ứng nhu cầu về khóa học. Công ty đã tuyển bạn làm nhà phát triển Power Platform để hỗ trợ xây dựng giải pháp ít mã giúp quản lý bài tập của học sinh và hóa đơn. Giải pháp cần giúp theo dõi và quản lý bài tập của học sinh thông qua một ứng dụng, đồng thời tự động hóa quy trình xử lý hóa đơn thông qua quy trình làm việc. Bạn được yêu cầu sử dụng AI tạo sinh để phát triển giải pháp.

Khi mới bắt đầu sử dụng Copilot, bạn có thể dùng [Thư viện lời nhắc Copilot của Power Platform](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) để bắt đầu với các lời nhắc. Thư viện này chứa danh sách lời nhắc bạn có thể dùng để xây dựng ứng dụng và luồng bằng Copilot. Bạn cũng có thể tham khảo các lời nhắc trong thư viện để biết cách mô tả yêu cầu của mình với Copilot.

### Xây dựng ứng dụng theo dõi bài tập của học sinh cho công ty khởi nghiệp của chúng ta

Các nhà giáo dục tại công ty khởi nghiệp của chúng ta gặp khó khăn trong việc theo dõi bài tập của học sinh. Họ đã dùng bảng tính để theo dõi bài tập, nhưng việc quản lý ngày càng khó khăn khi số lượng học sinh tăng lên. Họ đề nghị bạn xây dựng một ứng dụng giúp theo dõi và quản lý bài tập của học sinh. Ứng dụng cần cho phép họ thêm bài tập mới, xem bài tập, cập nhật bài tập và xóa bài tập. Ứng dụng cũng cần cho phép nhà giáo dục và học sinh xem những bài tập đã được chấm điểm và những bài chưa được chấm điểm.

Bạn sẽ xây dựng ứng dụng bằng Copilot trong Power Apps theo các bước dưới đây:

1. Truy cập [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) màn hình chính.

1. Sử dụng vùng văn bản trên màn hình chính để mô tả ứng dụng bạn muốn xây dựng. Ví dụ: **_Tôi muốn xây dựng một ứng dụng để theo dõi và quản lý bài tập của học sinh_**. Nhấp vào nút **Gửi** để gửi lời nhắc đến AI Copilot.

![Mô tả ứng dụng bạn muốn xây dựng](../../../translated_images/vi/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot sẽ đề xuất một bảng Dataverse với các trường cần thiết để lưu trữ dữ liệu bạn muốn theo dõi cùng một số dữ liệu mẫu. Sau đó, bạn có thể tùy chỉnh bảng để đáp ứng nhu cầu của mình bằng tính năng trợ lý AI Copilot thông qua các bước hội thoại.

   > **Quan trọng**: Dataverse là nền tảng dữ liệu cơ sở cho Power Platform. Đây là nền tảng dữ liệu ít mã dùng để lưu trữ dữ liệu của ứng dụng. Dịch vụ này được quản lý hoàn toàn, lưu trữ dữ liệu an toàn trên Microsoft Cloud và được cung cấp trong môi trường Power Platform của bạn. Dịch vụ có các chức năng quản trị dữ liệu tích hợp, chẳng hạn như phân loại dữ liệu, phả hệ dữ liệu, kiểm soát quyền truy cập chi tiết và nhiều tính năng khác. Bạn có thể tìm hiểu thêm về Dataverse [tại đây](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Các trường được đề xuất trong bảng mới](../../../translated_images/vi/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Các nhà giáo dục muốn gửi email cho học sinh đã nộp bài tập để cập nhật tiến độ bài làm cho các em. Bạn có thể dùng Copilot để thêm một trường mới vào bảng nhằm lưu địa chỉ email của học sinh. Ví dụ: bạn có thể dùng lời nhắc sau để thêm trường mới vào bảng: **_Tôi muốn thêm một cột để lưu email của học sinh_**. Nhấp vào nút **Gửi** để gửi lời nhắc đến AI Copilot.

![Thêm trường mới](../../../translated_images/vi/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot sẽ tạo một trường mới, sau đó bạn có thể tùy chỉnh trường đó để đáp ứng nhu cầu của mình.

1. Khi hoàn tất bảng, hãy nhấp vào nút **Tạo ứng dụng** để tạo ứng dụng.

1. AI Copilot sẽ tạo một ứng dụng Canvas thích ứng dựa trên mô tả của bạn. Sau đó, bạn có thể tùy chỉnh ứng dụng để đáp ứng nhu cầu của mình.

1. Để nhà giáo dục gửi email cho học sinh, bạn có thể dùng Copilot để thêm màn hình mới vào ứng dụng. Ví dụ: bạn có thể dùng lời nhắc sau để thêm màn hình mới vào ứng dụng: **_Tôi muốn thêm một màn hình để gửi email cho học sinh_**. Nhấp vào nút **Gửi** để gửi lời nhắc đến AI Copilot.

![Thêm màn hình mới bằng hướng dẫn trong lời nhắc](../../../translated_images/vi/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot sẽ tạo một màn hình mới, sau đó bạn có thể tùy chỉnh màn hình đó để đáp ứng nhu cầu của mình.

1. Khi hoàn tất ứng dụng, hãy nhấp vào **Lưu** để lưu ứng dụng.

1. Để chia sẻ ứng dụng với các nhà giáo dục, hãy nhấp vào **Chia sẻ** rồi nhấp vào nút **Chia sẻ** một lần nữa. Sau đó, bạn có thể chia sẻ ứng dụng với các nhà giáo dục bằng cách nhập địa chỉ email của họ.

> **Bài tập về nhà**: Ứng dụng bạn vừa tạo là một khởi đầu tốt nhưng vẫn có thể được cải thiện. Với tính năng email, các nhà giáo dục chỉ có thể gửi email cho học viên theo cách thủ công bằng cách nhập địa chỉ email của họ. Bạn có thể dùng Copilot để tạo một quy trình tự động hóa cho phép các nhà giáo dục tự động gửi email cho học viên khi họ nộp bài tập không? Gợi ý: với lời nhắc phù hợp, bạn có thể dùng Copilot trong Power Automate để xây dựng quy trình này.

### Tạo bảng thông tin hóa đơn cho công ty khởi nghiệp của chúng ta

Đội ngũ tài chính của công ty khởi nghiệp chúng ta đang gặp khó khăn trong việc theo dõi hóa đơn. Họ đã dùng bảng tính để theo dõi hóa đơn, nhưng việc quản lý ngày càng khó khăn khi số lượng hóa đơn tăng lên. Họ đề nghị bạn tạo một bảng giúp lưu trữ, theo dõi và quản lý thông tin về các hóa đơn nhận được. Bảng này sẽ được dùng để xây dựng quy trình tự động hóa trích xuất tất cả thông tin hóa đơn và lưu trữ trong bảng. Bảng cũng cần cho phép đội ngũ tài chính xem những hóa đơn đã thanh toán và chưa thanh toán.

Power Platform có một nền tảng dữ liệu cơ sở tên là Dataverse, cho phép bạn lưu trữ dữ liệu cho ứng dụng và giải pháp của mình. Dataverse cung cấp một nền tảng dữ liệu ít cần viết mã để lưu trữ dữ liệu của ứng dụng. Đây là một dịch vụ được quản lý hoàn toàn, lưu trữ dữ liệu an toàn trên Microsoft Cloud và được cung cấp trong môi trường Power Platform của bạn. Dịch vụ này có các khả năng quản trị dữ liệu tích hợp, chẳng hạn như phân loại dữ liệu, dòng dữ liệu, kiểm soát truy cập chi tiết và nhiều tính năng khác. Bạn có thể tìm hiểu thêm [về Dataverse tại đây](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

Vì sao chúng ta nên sử dụng Dataverse cho công ty khởi nghiệp? Các bảng tiêu chuẩn và tùy chỉnh trong Dataverse cung cấp tùy chọn lưu trữ dữ liệu an toàn trên đám mây. Bảng cho phép bạn lưu trữ nhiều loại dữ liệu khác nhau, tương tự như cách bạn có thể sử dụng nhiều trang tính trong cùng một sổ làm việc Excel. Bạn có thể dùng bảng để lưu trữ dữ liệu phù hợp với nhu cầu của tổ chức hoặc doanh nghiệp. Một số lợi ích mà công ty khởi nghiệp của chúng ta nhận được khi sử dụng Dataverse bao gồm nhưng không giới hạn ở:

- **Dễ quản lý**: Cả siêu dữ liệu lẫn dữ liệu đều được lưu trữ trên đám mây, vì vậy bạn không cần lo lắng về cách lưu trữ hay quản lý chúng. Bạn có thể tập trung vào việc xây dựng ứng dụng và giải pháp.

- **Bảo mật**: Dataverse cung cấp tùy chọn lưu trữ dữ liệu an toàn trên đám mây. Bạn có thể kiểm soát người có quyền truy cập vào dữ liệu trong bảng và cách họ truy cập dữ liệu bằng bảo mật dựa trên vai trò.

- **Siêu dữ liệu phong phú**: Các kiểu dữ liệu và mối quan hệ được sử dụng trực tiếp trong Power Apps

- **Logic và xác thực**: Bạn có thể sử dụng quy tắc nghiệp vụ, trường được tính toán và quy tắc xác thực để thực thi logic nghiệp vụ và duy trì độ chính xác của dữ liệu.

Giờ đây khi đã biết Dataverse là gì và vì sao nên sử dụng nền tảng này, hãy cùng tìm hiểu cách dùng Copilot để tạo bảng trong Dataverse đáp ứng yêu cầu của đội ngũ tài chính.

> **Lưu ý** : Bạn sẽ sử dụng bảng này trong phần tiếp theo để xây dựng quy trình tự động hóa trích xuất tất cả thông tin hóa đơn và lưu trữ trong bảng.

Để tạo bảng trong Dataverse bằng Copilot, hãy làm theo các bước dưới đây:

1. Đi đến màn hình chính [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) .

2. Trên thanh điều hướng bên trái, chọn **Bảng** rồi nhấp vào **Mô tả bảng mới**.

![Chọn bảng mới](../../../translated_images/vi/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. Trên màn hình **Mô tả bảng mới** , hãy dùng vùng văn bản để mô tả bảng bạn muốn tạo. Ví dụ: **_Tôi muốn tạo một bảng để lưu trữ thông tin hóa đơn_**. Nhấp vào nút **Gửi** để gửi lời nhắc cho Copilot AI.

![Mô tả bảng](../../../translated_images/vi/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot AI sẽ đề xuất một bảng Dataverse cùng các trường cần thiết để lưu trữ dữ liệu bạn muốn theo dõi và một số dữ liệu mẫu. Sau đó, bạn có thể tùy chỉnh bảng theo nhu cầu bằng tính năng trợ lý Copilot AI thông qua các bước hội thoại.

![Bảng Dataverse được đề xuất](../../../translated_images/vi/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. Đội ngũ tài chính muốn gửi email cho nhà cung cấp để cập nhật trạng thái hiện tại của hóa đơn. Bạn có thể dùng Copilot để thêm một trường mới vào bảng nhằm lưu trữ email của nhà cung cấp. Ví dụ: bạn có thể dùng lời nhắc sau để thêm trường mới vào bảng: **_Tôi muốn thêm một cột để lưu trữ email của nhà cung cấp_**. Nhấp vào nút **Gửi** để gửi lời nhắc cho Copilot AI.

1. Copilot AI sẽ tạo một trường mới, sau đó bạn có thể tùy chỉnh trường đó theo nhu cầu.

1. Khi hoàn tất bảng, hãy nhấp vào nút **Tạo** để tạo bảng.

## Các mô hình AI trong Power Platform với AI Builder

AI Builder là một chức năng AI ít cần viết mã có trong Power Platform, cho phép bạn sử dụng các mô hình AI để tự động hóa quy trình và dự đoán kết quả. Với AI Builder, bạn có thể đưa AI vào ứng dụng và luồng kết nối với dữ liệu trong Dataverse hoặc nhiều nguồn dữ liệu đám mây khác nhau, chẳng hạn như SharePoint, OneDrive hoặc Azure.

## Mô hình AI dựng sẵn và mô hình AI tùy chỉnh

AI Builder cung cấp hai loại mô hình AI: mô hình AI dựng sẵn và mô hình AI tùy chỉnh. Mô hình AI dựng sẵn đã sẵn sàng để sử dụng, do Microsoft huấn luyện và có sẵn trong Power Platform. Những mô hình này giúp bạn bổ sung trí tuệ cho ứng dụng và luồng mà không cần thu thập dữ liệu rồi tự xây dựng, huấn luyện và phát hành mô hình. Bạn có thể dùng các mô hình này để tự động hóa quy trình và dự đoán kết quả.

Một số mô hình AI dựng sẵn có trong Power Platform bao gồm:

- **Trích xuất cụm từ khóa**: Mô hình này trích xuất các cụm từ khóa từ văn bản.
- **Phát hiện ngôn ngữ**: Mô hình này phát hiện ngôn ngữ của văn bản.
- **Phân tích cảm xúc**: Mô hình này phát hiện sắc thái tích cực, tiêu cực, trung tính hoặc hỗn hợp trong văn bản.
- **Trình đọc danh thiếp**: Mô hình này trích xuất thông tin từ danh thiếp.
- **Nhận dạng văn bản**: Mô hình này trích xuất văn bản từ hình ảnh.
- **Phát hiện đối tượng**: Mô hình này phát hiện và trích xuất đối tượng từ hình ảnh.
- **Xử lý tài liệu**: Mô hình này trích xuất thông tin từ biểu mẫu.
- **Xử lý hóa đơn**: Mô hình này trích xuất thông tin từ hóa đơn.

Với các mô hình AI tùy chỉnh, bạn có thể đưa mô hình của riêng mình vào AI Builder để mô hình hoạt động như bất kỳ mô hình tùy chỉnh nào của AI Builder, cho phép bạn huấn luyện mô hình bằng dữ liệu của mình. Bạn có thể dùng các mô hình này để tự động hóa quy trình và dự đoán kết quả trong cả Power Apps lẫn Power Automate. Khi sử dụng mô hình của riêng mình, sẽ có một số giới hạn áp dụng. Đọc thêm về các [giới hạn này](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![Các mô hình AI Builder](../../../translated_images/vi/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Bài tập #2 - Xây dựng luồng xử lý hóa đơn cho công ty khởi nghiệp của chúng ta

Đội ngũ tài chính đang gặp khó khăn trong việc xử lý hóa đơn. Họ đã dùng bảng tính để theo dõi hóa đơn, nhưng việc quản lý ngày càng khó khăn khi số lượng hóa đơn tăng lên. Họ đề nghị bạn xây dựng một quy trình làm việc giúp xử lý hóa đơn bằng AI. Quy trình này cần cho phép họ trích xuất thông tin từ hóa đơn và lưu trữ thông tin trong bảng Dataverse. Quy trình cũng cần cho phép họ gửi email chứa thông tin đã trích xuất cho đội ngũ tài chính.

Giờ đây khi đã biết AI Builder là gì và vì sao nên sử dụng nền tảng này, hãy cùng tìm hiểu cách dùng mô hình AI xử lý hóa đơn trong AI Builder mà chúng ta đã đề cập trước đó để xây dựng quy trình làm việc giúp đội ngũ tài chính xử lý hóa đơn.

Để xây dựng quy trình làm việc giúp đội ngũ tài chính xử lý hóa đơn bằng mô hình AI xử lý hóa đơn trong AI Builder, hãy làm theo các bước dưới đây:

1. Đi đến màn hình chính [Power Automate](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) .

2. Dùng vùng văn bản trên màn hình chính để mô tả quy trình làm việc bạn muốn xây dựng. Ví dụ: **_Xử lý hóa đơn khi hóa đơn đến hộp thư của tôi_**. Nhấp vào nút **Gửi** để gửi lời nhắc cho Copilot AI.

   ![Copilot trong Power Automate](../../../translated_images/vi/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. Copilot AI sẽ đề xuất các hành động cần thực hiện để hoàn thành tác vụ bạn muốn tự động hóa. Bạn có thể nhấp vào nút **Tiếp theo** để xem các bước tiếp theo.

4. Ở bước tiếp theo, Power Automate sẽ yêu cầu bạn thiết lập các kết nối cần thiết cho luồng. Sau khi hoàn tất, hãy nhấp vào nút **Tạo luồng** để tạo luồng.

5. Copilot AI sẽ tạo một luồng, sau đó bạn có thể tùy chỉnh luồng theo nhu cầu.

6. Cập nhật trình kích hoạt của luồng và đặt **Thư mục** thành thư mục lưu trữ hóa đơn. Ví dụ: bạn có thể đặt thư mục là **Hộp thư đến**. Nhấp vào **Hiển thị tùy chọn nâng cao** và đặt **Chỉ với tệp đính kèm** thành **Có**. Điều này sẽ đảm bảo luồng chỉ chạy khi nhận được email có tệp đính kèm trong thư mục.

7. Xóa các hành động sau khỏi luồng: **HTML thành văn bản**, **Soạn**, **Soạn 2**, **Soạn 3** và **Soạn 4** vì bạn sẽ không sử dụng chúng.

8. Xóa hành động **Điều kiện** khỏi luồng vì bạn sẽ không sử dụng hành động này. Luồng sẽ trông giống như ảnh chụp màn hình sau:

   ![Power Automate, xóa hành động](../../../translated_images/vi/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Nhấp vào nút **Thêm hành động** và tìm kiếm **Dataverse**. Chọn hành động **Thêm hàng mới** .

10. Trong hành động **Trích xuất thông tin từ hóa đơn** , hãy cập nhật **Tệp hóa đơn** để trỏ đến **Nội dung tệp đính kèm** từ email. Điều này sẽ đảm bảo luồng trích xuất thông tin từ tệp đính kèm hóa đơn.

11. Chọn **Bảng** mà bạn đã tạo trước đó. Ví dụ: bạn có thể chọn bảng **Thông tin hóa đơn** . Chọn nội dung động từ hành động trước đó để điền các trường sau:

    - ID
    - Số tiền
    - Ngày
    - Tên
    - Trạng thái - Đặt **Trạng thái** thành **Đang chờ xử lý**.
    - Email nhà cung cấp - Sử dụng nội dung động **Từ** từ trình kích hoạt **Khi có email mới đến** .

    ![Power Automate, thêm hàng](../../../translated_images/vi/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. Khi hoàn tất luồng, hãy nhấp vào nút **Lưu** để lưu luồng. Sau đó, bạn có thể kiểm tra luồng bằng cách gửi email có hóa đơn đến thư mục đã chỉ định trong trình kích hoạt.

> **Bài tập về nhà**: Luồng bạn vừa xây dựng là một khởi đầu tốt; giờ bạn cần suy nghĩ cách tạo quy trình tự động hóa cho phép đội ngũ tài chính gửi email cho nhà cung cấp để cập nhật trạng thái hiện tại của hóa đơn. Gợi ý: luồng phải chạy khi trạng thái hóa đơn thay đổi.

## Sử dụng mô hình AI tạo văn bản trong Power Automate

Mô hình AI Tạo văn bản bằng GPT trong AI Builder cho phép bạn tạo văn bản dựa trên lời nhắc và được cung cấp bởi Microsoft Azure OpenAI Service. Với chức năng này, bạn có thể tích hợp GPT ((Generative Pre-Trained Transformer)) vào ứng dụng và luồng để xây dựng nhiều loại luồng tự động và ứng dụng cung cấp thông tin chuyên sâu.

Các mô hình GPT trải qua quá trình huấn luyện chuyên sâu trên lượng dữ liệu khổng lồ, nhờ đó có thể tạo ra văn bản gần giống ngôn ngữ của con người khi được cung cấp lời nhắc. Khi được tích hợp với tự động hóa quy trình làm việc, các mô hình AI như GPT có thể được tận dụng để đơn giản hóa và tự động hóa nhiều tác vụ.

Ví dụ: bạn có thể xây dựng luồng để tự động tạo văn bản cho nhiều trường hợp sử dụng, chẳng hạn như bản nháp email, mô tả sản phẩm và nhiều nội dung khác. Bạn cũng có thể dùng mô hình này để tạo văn bản cho nhiều ứng dụng, chẳng hạn như chatbot và ứng dụng dịch vụ khách hàng, giúp nhân viên dịch vụ khách hàng phản hồi các yêu cầu của khách hàng một cách hiệu quả.

![tạo lời nhắc](../../../translated_images/vi/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

Để tìm hiểu cách sử dụng mô hình AI này trong Power Automate, hãy xem mô-đun [Thêm trí tuệ với AI Builder và GPT](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) .

## Làm tốt lắm! Tiếp tục học tập

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập bài học về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

Bạn muốn tùy chỉnh và khai thác Copilot hiệu quả hơn? Khám phá [Awesome Copilot](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) — bộ sưu tập hướng dẫn, tác tử, kỹ năng và cấu hình do cộng đồng đóng góp, giúp bạn tận dụng tối đa GitHub Copilot.

Hãy chuyển đến Bài học 11, nơi chúng ta sẽ tìm hiểu cách [tích hợp AI tạo sinh với Function Calling](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->