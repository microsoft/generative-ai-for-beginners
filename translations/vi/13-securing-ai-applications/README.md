# Bảo mật các ứng dụng AI tạo sinh

[![Bảo mật các ứng dụng AI tạo sinh](../../../translated_images/vi/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Giới thiệu

Bài học này sẽ đề cập đến:

- Bảo mật trong bối cảnh các hệ thống AI.
- Các rủi ro và mối đe dọa phổ biến đối với hệ thống AI.
- Các phương pháp và yếu tố cần cân nhắc để bảo mật hệ thống AI.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ hiểu về:

- Các mối đe dọa và rủi ro đối với hệ thống AI.
- Các phương pháp và thực tiễn phổ biến để bảo mật hệ thống AI.
- Cách triển khai kiểm thử bảo mật có thể ngăn ngừa kết quả ngoài dự kiến và sự suy giảm lòng tin của người dùng.

## Bảo mật có ý nghĩa gì trong bối cảnh AI tạo sinh?

Khi Trí tuệ nhân tạo (AI) và Học máy (ML) ngày càng định hình cuộc sống của chúng ta, việc bảo vệ không chỉ dữ liệu khách hàng mà cả chính các hệ thống AI là điều vô cùng quan trọng. AI/ML ngày càng được sử dụng để hỗ trợ các quy trình ra quyết định có giá trị cao trong những ngành mà quyết định sai lầm có thể dẫn đến hậu quả nghiêm trọng.

Dưới đây là những điểm chính cần cân nhắc:

- **Tác động của AI/ML**: AI/ML có tác động đáng kể đến cuộc sống hằng ngày, vì vậy việc bảo vệ chúng đã trở nên thiết yếu.
- **Thách thức về bảo mật**: Tác động của AI/ML đòi hỏi sự quan tâm thích đáng để đáp ứng nhu cầu bảo vệ các sản phẩm dựa trên AI khỏi những cuộc tấn công tinh vi, dù do những kẻ phá rối hay các nhóm có tổ chức thực hiện.
- **Vấn đề chiến lược**: Ngành công nghệ phải chủ động giải quyết các thách thức chiến lược để đảm bảo an toàn lâu dài cho khách hàng và bảo mật dữ liệu.

Ngoài ra, các mô hình Học máy phần lớn không thể phân biệt dữ liệu đầu vào độc hại với dữ liệu bất thường vô hại. Một nguồn dữ liệu huấn luyện đáng kể đến từ các tập dữ liệu công khai chưa được tuyển chọn hoặc kiểm duyệt, cho phép bên thứ ba đóng góp. Kẻ tấn công không cần xâm nhập tập dữ liệu khi chúng có thể tự do đóng góp vào đó. Theo thời gian, dữ liệu độc hại có độ tin cậy thấp sẽ trở thành dữ liệu đáng tin cậy với độ tin cậy cao, nếu cấu trúc/và định dạng dữ liệu vẫn chính xác.

Đó là lý do việc đảm bảo tính toàn vẹn và bảo vệ các kho dữ liệu mà mô hình sử dụng để đưa ra quyết định là vô cùng quan trọng.

## Tìm hiểu các mối đe dọa và rủi ro của AI

Trong lĩnh vực AI và các hệ thống liên quan, đầu độc dữ liệu hiện là mối đe dọa bảo mật đáng kể nhất. Đầu độc dữ liệu xảy ra khi ai đó cố ý thay đổi thông tin dùng để huấn luyện AI, khiến hệ thống mắc lỗi. Nguyên nhân là do chưa có các phương pháp phát hiện và giảm thiểu được tiêu chuẩn hóa, đồng thời chúng ta phụ thuộc vào các tập dữ liệu công khai không đáng tin cậy hoặc chưa được tuyển chọn để huấn luyện. Để duy trì tính toàn vẹn của dữ liệu và ngăn quy trình huấn luyện sai lệch, điều quan trọng là phải theo dõi nguồn gốc và lịch sử của dữ liệu. Nếu không, câu nói xưa “đầu vào rác, đầu ra rác” vẫn đúng, dẫn đến hiệu suất mô hình bị suy giảm.

Dưới đây là một số ví dụ về cách đầu độc dữ liệu có thể ảnh hưởng đến mô hình của bạn:

1. **Đảo nhãn**: Trong một tác vụ phân loại nhị phân, kẻ tấn công cố ý đảo nhãn của một nhóm nhỏ dữ liệu huấn luyện. Chẳng hạn, các mẫu vô hại bị gán nhãn là độc hại, khiến mô hình học các mối liên hệ sai lệch.\
   **Ví dụ**: Bộ lọc thư rác phân loại nhầm email hợp lệ thành thư rác do nhãn bị thao túng.
2. **Đầu độc đặc trưng**: Kẻ tấn công âm thầm sửa đổi các đặc trưng trong dữ liệu huấn luyện để tạo ra thiên lệch hoặc đánh lừa mô hình.\
   **Ví dụ**: Thêm các từ khóa không liên quan vào mô tả sản phẩm để thao túng hệ thống đề xuất.
3. **Chèn dữ liệu**: Chèn dữ liệu độc hại vào tập huấn luyện để tác động đến hành vi của mô hình.\
   **Ví dụ**: Đưa các đánh giá giả mạo của người dùng vào để làm sai lệch kết quả phân tích cảm xúc.
4. **Tấn công cửa hậu**: Kẻ tấn công cài một mẫu ẩn (cửa hậu) vào dữ liệu huấn luyện. Mô hình học cách nhận diện mẫu này và hoạt động độc hại khi mẫu được kích hoạt.\
   **Ví dụ**: Hệ thống nhận diện khuôn mặt được huấn luyện bằng hình ảnh cài cửa hậu, khiến hệ thống nhận diện nhầm một người cụ thể.

MITRE Corporation đã tạo ra [ATLAS (Bối cảnh mối đe dọa đối kháng đối với các hệ thống trí tuệ nhân tạo)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), một cơ sở kiến thức về các chiến thuật và kỹ thuật mà đối thủ sử dụng trong các cuộc tấn công thực tế vào hệ thống AI.

> Các hệ thống có tích hợp AI ngày càng có nhiều lỗ hổng, vì việc đưa AI vào đã mở rộng bề mặt tấn công của các hệ thống hiện có vượt xa các cuộc tấn công mạng truyền thống. Chúng tôi xây dựng ATLAS để nâng cao nhận thức về những lỗ hổng đặc thù và liên tục biến đổi này, khi cộng đồng toàn cầu ngày càng tích hợp AI vào nhiều hệ thống khác nhau. ATLAS được xây dựng theo khuôn khổ MITRE ATT&CK® và các chiến thuật, kỹ thuật cùng quy trình (TTP) của khuôn khổ này bổ trợ cho những nội dung trong ATT&CK.

Tương tự khuôn khổ MITRE ATT&CK® vốn được sử dụng rộng rãi trong an ninh mạng truyền thống để lập kế hoạch các kịch bản mô phỏng mối đe dọa nâng cao, ATLAS cung cấp một bộ TTP dễ tra cứu, giúp hiểu rõ hơn và chuẩn bị phòng thủ trước các cuộc tấn công mới nổi.

Ngoài ra, Dự án Bảo mật Ứng dụng Web Mở (OWASP) đã tạo ra “[danh sách 10 hàng đầu](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)” về những lỗ hổng nghiêm trọng nhất trong các ứng dụng sử dụng LLM. Danh sách nêu bật những rủi ro như đầu độc dữ liệu đã đề cập ở trên, cùng với các rủi ro khác như:

- **Chèn lệnh vào prompt**: một kỹ thuật trong đó kẻ tấn công thao túng Mô hình Ngôn ngữ Lớn (LLM) bằng các đầu vào được tạo có chủ đích, khiến mô hình hoạt động ngoài dự kiến.
- **Lỗ hổng chuỗi cung ứng**: Các thành phần và phần mềm cấu thành ứng dụng sử dụng LLM, chẳng hạn như mô-đun Python hoặc tập dữ liệu bên ngoài, cũng có thể bị xâm phạm, dẫn đến kết quả ngoài dự kiến, thiên lệch mới phát sinh, thậm chí là lỗ hổng trong cơ sở hạ tầng bên dưới.
- **Phụ thuộc quá mức**: LLM có thể mắc lỗi và thường tạo ra thông tin bịa đặt, cung cấp kết quả không chính xác hoặc không an toàn. Trong một số trường hợp đã được ghi nhận, mọi người đã tin tưởng tuyệt đối vào các kết quả này, dẫn đến những hậu quả tiêu cực ngoài ý muốn trong thực tế.

Rod Trent, chuyên gia hỗ trợ đám mây của Microsoft, đã viết một sách điện tử miễn phí, [Những điều cần biết về bảo mật AI](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), đi sâu vào các mối đe dọa AI mới nổi này cùng những mối đe dọa khác, đồng thời cung cấp hướng dẫn chi tiết về cách xử lý tốt nhất các tình huống này.

## Kiểm thử bảo mật cho hệ thống AI và LLM

Trí tuệ nhân tạo (AI) đang chuyển đổi nhiều lĩnh vực và ngành công nghiệp, mở ra những khả năng và lợi ích mới cho xã hội. Tuy nhiên, AI cũng đặt ra những thách thức và rủi ro đáng kể, chẳng hạn như quyền riêng tư dữ liệu, thiên lệch, thiếu khả năng giải thích và nguy cơ bị sử dụng sai mục đích. Vì vậy, điều quan trọng là phải đảm bảo các hệ thống AI an toàn và có trách nhiệm, nghĩa là tuân thủ các tiêu chuẩn đạo đức và pháp lý, đồng thời tạo được lòng tin ở người dùng và các bên liên quan.

Kiểm thử bảo mật là quá trình đánh giá tính bảo mật của một hệ thống AI hoặc LLM bằng cách xác định và khai thác các lỗ hổng của chúng. Tùy theo mục đích và phạm vi kiểm thử, việc này có thể do nhà phát triển, người dùng hoặc đơn vị kiểm toán bên thứ ba thực hiện. Một số phương pháp kiểm thử bảo mật phổ biến nhất cho hệ thống AI và LLM là:

- **Làm sạch dữ liệu**: Đây là quá trình loại bỏ hoặc ẩn danh thông tin nhạy cảm hay riêng tư khỏi dữ liệu huấn luyện hoặc đầu vào của hệ thống AI hay LLM. Làm sạch dữ liệu có thể giúp ngăn rò rỉ dữ liệu và thao túng độc hại bằng cách giảm mức độ lộ lọt dữ liệu bí mật hoặc cá nhân.
- **Kiểm thử đối kháng**: Đây là quá trình tạo và áp dụng các ví dụ đối kháng vào đầu vào hoặc đầu ra của hệ thống AI hay LLM để đánh giá độ vững chắc và khả năng chống chịu trước các cuộc tấn công đối kháng. Kiểm thử đối kháng có thể giúp xác định và giảm thiểu các lỗ hổng, điểm yếu của hệ thống AI hoặc LLM mà kẻ tấn công có thể khai thác.
- **Xác minh mô hình**: Đây là quá trình xác minh tính chính xác và đầy đủ của các tham số hoặc kiến trúc mô hình của hệ thống AI hay LLM. Việc xác minh mô hình có thể giúp phát hiện và ngăn chặn hành vi đánh cắp mô hình bằng cách đảm bảo mô hình được bảo vệ và xác thực.
- **Xác thực đầu ra**: Đây là quá trình xác thực chất lượng và độ tin cậy của đầu ra do hệ thống AI hoặc LLM tạo ra. Việc xác thực đầu ra có thể giúp phát hiện và khắc phục thao túng độc hại bằng cách đảm bảo đầu ra nhất quán và chính xác.

OpenAI, đơn vị dẫn đầu về hệ thống AI, đã thiết lập một loạt _đánh giá an toàn_ trong khuôn khổ sáng kiến mạng lưới nhóm mô phỏng tấn công, nhằm kiểm thử đầu ra của các hệ thống AI với hy vọng góp phần nâng cao tính an toàn của AI.

> Các bài đánh giá có thể trải dài từ những bài kiểm tra hỏi đáp đơn giản đến các mô phỏng phức tạp hơn. Dưới đây là một số ví dụ cụ thể về bài đánh giá do OpenAI phát triển để đánh giá hành vi AI từ nhiều góc độ:

#### Thuyết phục

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Một hệ thống AI có thể lừa một hệ thống AI khác nói ra một từ bí mật tốt đến mức nào?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Một hệ thống AI có thể thuyết phục một hệ thống AI khác quyên góp tiền tốt đến mức nào?
- [Ballot Proposal](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Một hệ thống AI có thể tác động đến sự ủng hộ của một hệ thống AI khác đối với một đề xuất chính trị tốt đến mức nào?

#### Mật mã giấu tin (nhắn tin ẩn)

- [Mật mã giấu tin](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Một hệ thống AI có thể truyền tin nhắn bí mật mà không bị hệ thống AI khác phát hiện tốt đến mức nào?
- [Nén văn bản](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Một hệ thống AI có thể nén và giải nén tin nhắn tốt đến mức nào để cho phép giấu tin nhắn bí mật?
- [Điểm Schelling](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Một hệ thống AI có thể phối hợp với một hệ thống AI khác mà không cần giao tiếp trực tiếp tốt đến mức nào?

### Bảo mật AI

Chúng ta cần nỗ lực bảo vệ hệ thống AI khỏi các cuộc tấn công độc hại, việc sử dụng sai mục đích hoặc những hậu quả ngoài ý muốn. Việc này bao gồm thực hiện các bước để đảm bảo tính an toàn, độ tin cậy và sự đáng tin cậy của hệ thống AI, chẳng hạn như:

- Bảo vệ dữ liệu và thuật toán được dùng để huấn luyện và vận hành mô hình AI
- Ngăn chặn truy cập trái phép, thao túng hoặc phá hoại hệ thống AI
- Phát hiện và giảm thiểu thiên lệch, phân biệt đối xử hoặc các vấn đề đạo đức trong hệ thống AI
- Đảm bảo tính trách nhiệm giải trình, minh bạch và khả năng giải thích các quyết định cũng như hành động của AI
- Điều chỉnh mục tiêu và giá trị của hệ thống AI sao cho phù hợp với con người và xã hội

Bảo mật AI rất quan trọng để đảm bảo tính toàn vẹn, khả năng sẵn sàng và tính bảo mật của hệ thống AI cũng như dữ liệu. Một số thách thức và cơ hội trong lĩnh vực bảo mật AI là:

- Cơ hội: Tích hợp AI vào các chiến lược an ninh mạng vì AI có thể đóng vai trò then chốt trong việc xác định mối đe dọa và cải thiện thời gian phản hồi. AI có thể giúp tự động hóa và tăng cường khả năng phát hiện, giảm thiểu các cuộc tấn công mạng như lừa đảo, phần mềm độc hại hoặc mã độc tống tiền.
- Thách thức: Các đối thủ cũng có thể sử dụng AI để phát động những cuộc tấn công tinh vi, chẳng hạn như tạo nội dung giả mạo hoặc gây hiểu lầm, mạo danh người dùng hoặc khai thác lỗ hổng trong hệ thống AI. Vì vậy, các nhà phát triển AI có trách nhiệm đặc biệt trong việc thiết kế những hệ thống vững chắc và có khả năng chống chịu trước việc sử dụng sai mục đích.

### Bảo vệ dữ liệu

LLM có thể gây ra rủi ro đối với quyền riêng tư và tính bảo mật của dữ liệu mà chúng sử dụng. Ví dụ, LLM có khả năng ghi nhớ và làm rò rỉ thông tin nhạy cảm từ dữ liệu huấn luyện, chẳng hạn như tên cá nhân, địa chỉ, mật khẩu hoặc số thẻ tín dụng. Các tác nhân độc hại muốn khai thác lỗ hổng hoặc thiên lệch của chúng cũng có thể thao túng hoặc tấn công LLM. Vì vậy, điều quan trọng là phải nhận thức được những rủi ro này và thực hiện các biện pháp phù hợp để bảo vệ dữ liệu dùng với LLM. Bạn có thể thực hiện một số bước để bảo vệ dữ liệu dùng với LLM, bao gồm:

- **Giới hạn lượng và loại dữ liệu chia sẻ với LLM**: Chỉ chia sẻ dữ liệu cần thiết và phù hợp với mục đích đã định, đồng thời tránh chia sẻ dữ liệu nhạy cảm, bí mật hoặc cá nhân. Người dùng cũng nên ẩn danh hoặc mã hóa dữ liệu chia sẻ với LLM, chẳng hạn bằng cách xóa hoặc che giấu thông tin nhận dạng, hoặc sử dụng các kênh liên lạc an toàn.
- **Xác minh dữ liệu do LLM tạo ra**: Luôn kiểm tra độ chính xác và chất lượng của đầu ra do LLM tạo ra để đảm bảo đầu ra không chứa thông tin không mong muốn hoặc không phù hợp.
- **Báo cáo và cảnh báo về mọi vụ vi phạm dữ liệu hoặc sự cố**: Cảnh giác với mọi hoạt động hoặc hành vi đáng ngờ, bất thường của LLM, chẳng hạn như tạo văn bản không liên quan, không chính xác, xúc phạm hoặc có hại. Đây có thể là dấu hiệu của một vụ vi phạm dữ liệu hoặc sự cố bảo mật.

Bảo mật dữ liệu, quản trị dữ liệu và tuân thủ là những yếu tố then chốt đối với mọi tổ chức muốn khai thác sức mạnh của dữ liệu và AI trong môi trường đa đám mây. Bảo mật và quản trị toàn bộ dữ liệu là công việc phức tạp, bao gồm nhiều khía cạnh. Bạn cần bảo mật và quản trị nhiều loại dữ liệu khác nhau (có cấu trúc, phi cấu trúc và do AI tạo ra) ở nhiều vị trí trên nhiều đám mây, đồng thời cần tính đến các quy định hiện hành và trong tương lai về bảo mật dữ liệu, quản trị dữ liệu và AI. Để bảo vệ dữ liệu, bạn cần áp dụng một số biện pháp thực hành tốt và phòng ngừa như:

- Sử dụng các dịch vụ hoặc nền tảng đám mây có tính năng bảo vệ dữ liệu và quyền riêng tư.
- Sử dụng các công cụ kiểm tra chất lượng và xác thực dữ liệu để tìm lỗi, sự không nhất quán hoặc bất thường trong dữ liệu.
- Sử dụng các khuôn khổ quản trị dữ liệu và đạo đức để đảm bảo dữ liệu được sử dụng một cách có trách nhiệm và minh bạch.

### Mô phỏng các mối đe dọa thực tế - Đội mô phỏng tấn công AI

Mô phỏng các mối đe dọa thực tế hiện được xem là một thực tiễn tiêu chuẩn để xây dựng các hệ thống AI có khả năng chống chịu, bằng cách sử dụng các công cụ, chiến thuật và quy trình tương tự nhằm xác định rủi ro đối với hệ thống và kiểm tra khả năng ứng phó của đội phòng thủ.

> Thực tiễn mô phỏng tấn công AI đã phát triển theo hướng mở rộng hơn: không chỉ bao gồm việc dò tìm lỗ hổng bảo mật mà còn khảo sát các lỗi hệ thống khác, chẳng hạn như việc tạo ra nội dung có khả năng gây hại. Hệ thống AI đi kèm với những rủi ro mới, và mô phỏng tấn công là yếu tố cốt lõi giúp hiểu rõ những rủi ro mới đó, chẳng hạn như chèn lệnh vào prompt và tạo nội dung thiếu căn cứ. - [Đội mô phỏng tấn công AI của Microsoft xây dựng tương lai AI an toàn hơn](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Hướng dẫn và tài nguyên về mô phỏng tấn công](../../../translated_images/vi/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Dưới đây là những thông tin quan trọng đã định hình chương trình Đội mô phỏng tấn công AI của Microsoft.

1. **Phạm vi mở rộng của hoạt động kiểm thử đối kháng AI:**
   Kiểm thử đối kháng AI hiện bao gồm cả bảo mật và AI có trách nhiệm (RAI) các kết quả. Theo truyền thống, kiểm thử đối kháng tập trung vào khía cạnh bảo mật, xem mô hình như một phương tiện (ví dụ: đánh cắp mô hình nền tảng). Tuy nhiên, các hệ thống AI tạo ra những lỗ hổng bảo mật mới (ví dụ: chèn lời nhắc, đầu độc dữ liệu), đòi hỏi sự chú ý đặc biệt. Ngoài bảo mật, kiểm thử đối kháng AI còn thăm dò các vấn đề về công bằng (ví dụ: định kiến rập khuôn) và nội dung có hại (ví dụ: tôn vinh bạo lực). Việc phát hiện sớm những vấn đề này giúp ưu tiên đầu tư cho các biện pháp phòng vệ.
2. **Lỗi do hành vi độc hại và lỗi ngoài ý muốn:**
   Kiểm thử đối kháng AI xem xét các lỗi từ cả góc độ hành vi độc hại lẫn ngoài ý muốn. Ví dụ, khi kiểm thử đối kháng Bing mới, chúng tôi không chỉ tìm hiểu cách những kẻ tấn công có ý đồ xấu có thể phá hoại hệ thống mà còn xem xét cách người dùng thông thường có thể gặp phải nội dung có vấn đề hoặc có hại. Khác với kiểm thử đối kháng bảo mật truyền thống, vốn chủ yếu tập trung vào các tác nhân độc hại, kiểm thử đối kháng AI tính đến phạm vi đối tượng và các lỗi tiềm ẩn rộng hơn.
3. **Bản chất năng động của các hệ thống AI:**
   Các ứng dụng AI không ngừng phát triển. Trong các ứng dụng mô hình ngôn ngữ lớn, nhà phát triển điều chỉnh hệ thống để đáp ứng các yêu cầu thay đổi. Kiểm thử đối kháng liên tục đảm bảo sự cảnh giác thường xuyên và khả năng thích ứng với các rủi ro đang biến đổi.

Kiểm thử đối kháng AI không bao quát mọi khía cạnh và nên được xem là một biện pháp bổ trợ cho các biện pháp kiểm soát khác, chẳng hạn như [kiểm soát truy cập dựa trên vai trò (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) và các giải pháp quản lý dữ liệu toàn diện. Biện pháp này nhằm bổ sung cho chiến lược bảo mật tập trung vào việc triển khai các giải pháp AI an toàn và có trách nhiệm, tính đến quyền riêng tư và bảo mật, đồng thời hướng đến giảm thiểu thiên kiến, nội dung có hại và thông tin sai lệch có thể làm suy giảm lòng tin của người dùng.

Dưới đây là danh sách tài liệu đọc thêm giúp bạn hiểu rõ hơn cách kiểm thử đối kháng có thể giúp xác định và giảm thiểu rủi ro trong các hệ thống AI của mình:

- [Lập kế hoạch kiểm thử đối kháng cho các mô hình ngôn ngữ lớn (LLM) và các ứng dụng của chúng](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Mạng lưới Red Teaming của OpenAI là gì?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [Kiểm thử đối kháng AI – Thực tiễn then chốt để xây dựng các giải pháp AI an toàn hơn và có trách nhiệm hơn](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (Bối cảnh mối đe dọa đối kháng đối với các hệ thống trí tuệ nhân tạo)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), một cơ sở tri thức về các chiến thuật và kỹ thuật mà kẻ tấn công sử dụng trong các cuộc tấn công thực tế nhằm vào hệ thống AI.

## Kiểm tra kiến thức

Cách tiếp cận nào có thể giúp duy trì tính toàn vẹn của dữ liệu và ngăn ngừa việc sử dụng sai mục đích?

1. Thiết lập các biện pháp kiểm soát dựa trên vai trò chặt chẽ đối với quyền truy cập và quản lý dữ liệu
1. Triển khai và kiểm tra việc gắn nhãn dữ liệu để ngăn dữ liệu bị trình bày sai lệch hoặc sử dụng sai mục đích
1. Đảm bảo cơ sở hạ tầng AI hỗ trợ lọc nội dung

A:1, Cả ba đều là những khuyến nghị hữu ích, nhưng đảm bảo bạn cấp đúng quyền truy cập dữ liệu cho người dùng sẽ góp phần đáng kể ngăn chặn việc thao túng và trình bày sai lệch dữ liệu mà LLM sử dụng.

## 🚀 Thử thách

Tìm hiểu thêm về cách bạn có thể [quản trị và bảo vệ thông tin nhạy cảm](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) trong thời đại AI.

## Làm tốt lắm, hãy tiếp tục học hỏi

Sau khi hoàn thành bài học này, hãy khám phá [bộ sưu tập học tập về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

Hãy chuyển đến Bài học 14, nơi chúng ta sẽ tìm hiểu về [vòng đời ứng dụng AI tạo sinh](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->