# MinerU WebUI – Trích xuất nội dung tài liệu

[English](README.md) · Tiếng Việt

## Chọn tiếng Việt

Đặt **Tiếng Việt** ở đầu danh sách ngôn ngữ ưu tiên của trình duyệt rồi tải lại giao diện. MinerU nhận cả `vi` và `vi-VN`. Nếu ngôn ngữ đầu tiên là tiếng Trung, giao diện dùng tiếng Trung giản thể. Các ngôn ngữ khác dùng bản tiếng Anh.

Lựa chọn này chỉ áp dụng cho giao diện. MinerU giữ nguyên tên tệp, nội dung tài liệu và thông báo gốc từ dịch vụ bên ngoài. Một số nút có sẵn của Gradio dùng bản dịch riêng của Gradio.

## Mở giao diện

Nếu đã chạy MinerU WebUI, hãy mở địa chỉ được in trong cửa sổ dòng lệnh. Nếu đang làm việc với mã nguồn từ nhánh này, bạn có thể cài hai gói cùng phiên bản từ thư mục gốc của kho mã trong môi trường Python riêng.

```powershell
uv pip install -e . -e ./webui
mineru-kit webui
```

Theo mặc định, WebUI khởi động một dịch vụ điều phối và một tiến trình phân tích trên máy. Để kết nối với dịch vụ V1 đang chạy, dùng `mineru-kit webui --api-url http://127.0.0.1:8000`. Khi dùng máy chủ khác, tệp sẽ được gửi đến máy chủ đó để xử lý.

## Chuyển đổi tài liệu

1. **Chọn tệp.** Nhấn **Chọn**, kéo thả tệp vào vùng tải lên hoặc dán một tệp hay hình ảnh từ bộ nhớ tạm. Bạn có thể xem trước PDF ngay sau khi chọn.
2. **Chọn mức phân tích.** Với PDF hoặc hình ảnh, các mức có sẵn phụ thuộc vào máy chủ. Tài liệu văn phòng, trang web và các định dạng được đọc trực tiếp dùng `flash` cho toàn bộ tài liệu.
3. **Chọn phạm vi trang.** Kéo hai đầu thanh chọn hoặc nhập số vào ô **Từ** và **Đến**. Trang đầu tiên là trang 1. Chọn từ 3 đến 5 nghĩa là xử lý cả trang 3, 4 và 5. Chuyển trang trong bản xem trước không làm thay đổi phạm vi đã chọn. Nếu máy chủ giới hạn số trang, nút chọn nhanh chỉ chọn số trang đầu tối đa được phép.
4. **Kiểm tra tùy chọn OCR.** Thông thường, MinerU tự xác định khi nào cần nhận dạng ký tự quang học (OCR). Nếu PDF có lớp văn bản bị lỗi, hãy bật **Buộc dùng OCR** để bỏ qua lớp này và nhận dạng lại chữ trên ảnh trang.
5. Nhấn **Chuyển đổi**. Theo dõi hàng đợi, thời gian xử lý và kết quả trong phần **Trạng thái mới nhất**. Dùng **Đặt lại** để xóa lựa chọn và kết quả đang hiển thị.

| Mức phân tích | Khi nào nên dùng |
| --- | --- |
| `flash` | Cần xem nhanh, lập chỉ mục hoặc đọc tài liệu có cấu trúc sẵn. |
| `basic` | Cần nhận dạng chữ, công thức hoặc bảng bằng các mô hình nhỏ. |
| `standard` | Tài liệu có bố cục phức tạp, cần kết hợp mô hình nhỏ với mô hình thị giác – ngôn ngữ (VLM). |
| `advanced` | Ưu tiên chất lượng cao nhất trong bốn mức và chấp nhận tốn thêm tài nguyên suy luận. |

[Xem mức phân tích và định dạng được hỗ trợ](https://opendatalab.github.io/MinerU/usage/tiers/)

## Đối chiếu kết quả với bản gốc

Trong thẻ **Markdown**, mở **Mục lục** để đi tới một đề mục. Với PDF và hình ảnh, chọn một vùng trên bản gốc để làm nổi bật nội dung tương ứng trong kết quả. Bạn cũng có thể chọn đoạn văn, tiêu đề, công thức hoặc hình có thông tin vị trí để trở lại vùng gốc.

Nếu một đoạn văn hoặc bảng được gộp từ nhiều trang, dùng **Trang gốc** để chuyển giữa các trang liên quan. Bạn vẫn có thể xem toàn bộ PDF theo số trang ban đầu dù chỉ chuyển đổi một phần.

### Xem trước tệp văn phòng và mã nguồn

- **Word, PowerPoint và Excel** cùng các định dạng WPS Office, OpenDocument và RTF có thể xem trước ngay trong trình duyệt. Bạn có thể chuyển trang tính trong sổ làm việc. Một số ký hiệu và bố cục phức tạp có thể khác bản gốc. Nếu trang tính quá lớn để xem trước, bạn vẫn có thể gửi tệp để phân tích.
- **Pages** dùng Quick Look trên máy chủ macOS. Trên nền tảng khác hoặc khi không tạo được bản xem trước đầy đủ, MinerU dùng ảnh trang đầu nếu có. Bạn vẫn có thể chuyển đổi tệp gốc.
- **Numbers** cho phép chuyển trang tính. Các bảng trên cùng một trang tính có thể xuất hiện ở các thẻ riêng.
- **Keynote** dùng Quick Look trên macOS để tạo bản xem trước PDF. Nếu không có bản PDF, trình xem trang chiếu có thể hiện cả trang chiếu ẩn. Khi chuyển đổi, MinerU đọc tệp `.key` gốc và bỏ qua các trang chiếu ẩn.
- **LaTeX** hiển thị mã nguồn `.tex` hoặc `.latex` và tự ngắt dòng dài. Tệp lớn có thể không được tô màu cú pháp hoặc đánh số dòng. Bản xem trước không biên dịch TeX hay tải các tệp được tham chiếu.

Trước khi chia sẻ kết quả, hãy kiểm tra ghi chú của người thuyết trình trong Keynote và nhận xét trong Word, kể cả tên tác giả và nhận xét đã được giải quyết.

## Tải kết quả

Mở **Tải xuống** trong khung kết quả rồi chọn định dạng.

- **Markdown và JSON** được tải xuống dưới dạng từng tệp ZIP riêng, mỗi tệp chứa nội dung và thư mục `images/` nếu có ảnh. JSON trong giao diện và tệp tải xuống đều là dữ liệu Structured Content.
- **HTML** dùng ảnh do WebUI đang chạy cung cấp. Để giữ cả văn bản lẫn ảnh khi đọc ngoại tuyến, hãy chọn gói ZIP Markdown.
- **DOCX, LaTeX, EPUB và PDF** cũng có trong trình đơn. Gói LaTeX chứa tệp `.tex` và ảnh. PDF được tạo từ kết quả phân tích nên có thể khác PDF ban đầu.
- Nếu cần **Middle JSON** để tạo thêm định dạng, hãy lấy từ gói `default` của Tasks hoặc dùng `mineru-kit parse --format middle_json` với các tham số đầu vào và đầu ra cần thiết.

## Giới hạn xử lý đồng thời

Theo mặc định, giao diện cục bộ và tiến trình do MinerU quản lý đều xử lý mỗi lần một lượt chuyển đổi. Lệnh `mineru-kit webui --concurrency 4` đặt cả hai giới hạn thành bốn. Khi dùng `--api-url`, dịch vụ có sẵn tự điều phối yêu cầu. Giới hạn bạn đặt chỉ áp dụng cho WebUI này.

Đặt `MINERU_WEBUI_CONCURRENCY` thành số nguyên dương để giới hạn tổng số lượt chuyển đổi qua giao diện và API Gradio. Tùy chọn trên dòng lệnh được ưu tiên. `--api-server-concurrency` là tên khác của `--concurrency`.

[Tài liệu WebUI gốc](https://opendatalab.github.io/MinerU/usage/webui/) · [Định dạng đầu ra](https://opendatalab.github.io/MinerU/reference/output_files/)
