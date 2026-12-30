"""Gradio 界面的多语言词典，不翻译文档正文或外部错误详情。"""

from __future__ import annotations

import html
import re

# 每项依次为英文、简体中文和越南文；同时供 Gradio 属性、Python HTML 和前端事件使用。
MESSAGES: dict[str, tuple[str, str, str]] = {
    "header_title": ("MinerU 4: Document Extraction", "MinerU 4：文档提取", "MinerU 4 – Trích xuất nội dung tài liệu"),
    # 套件名称中的不换行空格可避免窄屏把 WPS Office 等名称拆到两行。
    "header_subtitle": (
        "Convert PDF/OFD files, images, Microsoft\u00a0Office, WPS\u00a0Office, OpenDocument, "
        "Apple\u00a0iWork, LaTeX, EPUB, and web documents to Markdown and structured JSON.",
        "将 PDF/OFD、图片、Microsoft\u00a0Office、WPS\u00a0Office、OpenDocument、Apple\u00a0iWork、"
        "LaTeX、EPUB 和网页文档转为 Markdown 和结构化 JSON。",
        "Chuyển tệp PDF/OFD, hình ảnh, tài liệu Microsoft\u00a0Office, WPS\u00a0Office, OpenDocument, Apple\u00a0iWork, "
        "LaTeX, EPUB và trang web sang Markdown và JSON có cấu trúc.",
    ),
    "header_support_text": (
        "If you find our project helpful, please consider supporting us with a ⭐️!",
        "如果我们的项目对您有帮助，请点亮 ⭐️ 支持我们！",
        "Nếu thấy MinerU hữu ích, hãy tặng dự án một ⭐️ trên GitHub!",
    ),
    "stars": ("GitHub stars", "GitHub 星标", "Số sao trên GitHub"),
    "code": ("Code", "代码", "Mã nguồn"),
    "model": ("Models", "模型", "Mô hình"),
    "paper": ("Papers", "论文", "Bài báo"),
    "docs": ("Docs", "文档", "Tài liệu"),
    "docs_url": (
        "https://opendatalab.github.io/MinerU/",
        "https://opendatalab.github.io/MinerU/zh/",
        "https://opendatalab.github.io/MinerU/",
    ),
    "homepage": ("Homepage", "主页", "Trang chủ"),
    "download": ("Download", "下载", "Tải xuống"),
    "upload": ("Select a document to parse", "请选择要解析的文件", "Chọn tài liệu cần phân tích"),
    "upload_drop": (
        "Choose, drop or paste a document or image",
        "选择、拖放或粘贴文件或图片",
        "Chọn, kéo thả hoặc dán tài liệu hay hình ảnh",
    ),
    "upload_choose": ("Choose", "选择", "Chọn"),
    "upload_drag": ("Drop", "拖放", "Kéo thả"),
    "upload_paste": ("Paste", "粘贴", "Dán"),
    "upload_document": ("Document", "文档", "Tài liệu"),
    "upload_image": ("Image", "图片", "Hình ảnh"),
    "upload_or": ("or", "或", "hoặc"),
    "upload_retry": ("Retry", "重试", "Thử lại"),
    "upload_clear": ("Clear file", "清除文件", "Bỏ tệp đã chọn"),
    "upload_cancel": ("Cancel upload and clear file", "取消上传并清除文件", "Hủy tải lên và bỏ tệp đã chọn"),
    "upload_complete": ("Uploaded", "已上传", "Đã tải lên"),
    "upload_confirming": ("Confirming upload…", "正在确认上传…", "Đang xác nhận tệp đã tải lên…"),
    "upload_failed": ("Upload failed", "上传失败", "Tải lên thất bại"),
    "upload_size_unknown": ("Size unavailable", "大小未知", "Chưa rõ dung lượng"),
    "upload_progress": ("Upload progress", "上传进度", "Tiến độ tải lên"),
    "uploading": ("Uploading…", "正在上传…", "Đang tải lên…"),
    "upload_unsupported": ("Unsupported file type", "不支持此文件类型", "Loại tệp không được hỗ trợ"),
    "keynote_only": (
        "Choose a single-file Keynote presentation (.key).",
        "请选择单文件格式的 Keynote 演示文稿（.key）。",
        "Hãy chọn bài thuyết trình Keynote được lưu trong một tệp duy nhất (.key).",
    ),
    "pages_preview_missing": (
        "This Pages file has no usable first-page preview. You can still convert it.",
        "此 Pages 文件没有可用的首页预览，仍可转换。",
        "Không thể xem trước trang đầu của tệp Pages này. Bạn vẫn có thể chuyển đổi tệp.",
    ),
    "preview_first_page": ("First page", "首页预览", "Trang đầu"),
    "tex_source": ("LaTeX source", "LaTeX 源码", "Mã nguồn LaTeX"),
    "tex_preview_failed": (
        "Choose a UTF-8 TeX file up to 8 MiB.",
        "请选择不超过 8 MiB 的 UTF-8 TeX 源文件。",
        "Hãy chọn tệp TeX được mã hóa bằng UTF-8, dung lượng tối đa 8 MiB.",
    ),
    "preparing_pdf": ("Preparing PDF preview…", "正在准备 PDF 预览…", "Đang chuẩn bị bản xem trước PDF…"),
    "tier": ("Parsing tier", "解析等级", "Mức phân tích"),
    "tier_value": ("Parsing tier: {tier}{notice}", "解析等级：{tier}{notice}", "Mức phân tích: {tier}{notice}"),
    "tier_flash": ("flash", "flash（极速）", "flash (siêu nhanh)"),
    "tier_basic": ("basic (medium)", "basic（中）", "basic (trung bình)"),
    "tier_standard": ("standard (high)", "standard（高）", "standard (cao)"),
    "tier_advanced": ("advanced (xhigh)", "advanced（极高）", "advanced (rất cao)"),
    "tier_compact_flash": ("flash", "flash · 极速", "flash · siêu nhanh"),
    "tier_compact_basic": ("basic · medium", "basic · 中", "basic · trung bình"),
    "tier_compact_standard": ("standard · high", "standard · 高", "standard · cao"),
    "tier_compact_advanced": ("advanced · xhigh", "advanced · 极高", "advanced · rất cao"),
    "tier_reset": ("Reset to default: {tier}", "恢复默认等级：{tier}", "Đặt lại về mức mặc định: {tier}"),
    "tier_at_default": ("Already at default: {tier}", "已是默认等级：{tier}", "Đang dùng mức mặc định: {tier}"),
    "tier_locked": ("This format uses Flash", "当前格式固定使用 Flash", "Định dạng này luôn dùng mức Flash"),
    "runtime_device_gpu": ("GPU acceleration", "GPU 加速", "Tăng tốc bằng GPU"),
    "runtime_device_cpu": ("CPU mode", "CPU 模式", "Chế độ CPU"),
    "runtime_device_unknown": ("Device status unknown", "设备状态未知", "Chưa rõ trạng thái thiết bị"),
    "tier_unavailable_suffix": (" (unavailable on this server)", "（当前服务不可用）", " (không khả dụng trên máy chủ này)"),
    "force_ocr": ("Force OCR", "强制 OCR", "Buộc dùng OCR"),
    "force_ocr_info": (
        "Ignore the PDF text layer and perform OCR",
        "忽略 PDF 文本层并进行 OCR",
        "Bỏ qua lớp văn bản của tệp PDF và nhận dạng ký tự quang học (OCR)",
    ),
    "page_range": ("Page range", "页码范围", "Phạm vi trang"),
    "start_page": ("Start page", "起始页", "Trang bắt đầu"),
    "end_page": ("End page", "结束页", "Trang kết thúc"),
    "start_page_short": ("From", "起始", "Từ"),
    "end_page_short": ("To", "结束", "Đến"),
    "page_count": ("{count} pages", "{count} 页", "{count} trang"),
    "page_limit": ("Max {count}", "单次最多 {count} 页", "Tối đa {count} trang"),
    "page_first": ("First {count}", "前 {count} 页", "{count} trang đầu"),
    "page_all": ("All", "全部", "Tất cả"),
    "page_interval": ("Pages {start}–{end}", "第 {start}–{end} 页", "Trang {start}–{end}"),
    "page_single": ("Page {page}", "第 {page} 页", "Trang {page}"),
    "page_read_failed_short": ("Page count unavailable", "无法读取页数", "Không đọc được số trang"),
    "page_unlimited": ("No limit", "不限页数", "Không giới hạn số trang"),
    "reading_pages": ("Reading PDF page count…", "正在读取 PDF 页数…", "Đang đọc số trang của tệp PDF…"),
    "page_read_failed": (
        "Cannot read the PDF page count. Check whether the file is damaged or password-protected.",
        "无法读取 PDF 页数，请检查文件是否损坏或需要密码。",
        "Không đọc được số trang của tệp PDF. Hãy kiểm tra xem tệp có bị hỏng hoặc được bảo vệ bằng mật khẩu không.",
    ),
    "page_limit_exceeded": (
        "At most {limit} pages can be parsed per conversion; {count} pages are selected.",
        "单次最多解析 {limit} 页，当前选择了 {count} 页。",
        "Mỗi lần chuyển đổi chỉ có thể phân tích tối đa {limit} trang. Bạn đã chọn {count} trang.",
    ),
    "flash_unavailable": (
        "This format requires Flash, which is unavailable on this server",
        "该格式仅支持 Flash，当前服务不可用",
        "Định dạng này cần mức Flash nhưng máy chủ hiện không hỗ trợ mức này.",
    ),
    "convert": ("Convert", "转换", "Chuyển đổi"),
    "clear": ("Clear", "清除", "Đặt lại"),
    "preview": ("Document preview", "文档预览", "Xem trước tài liệu"),
    "pdf_loading": ("Loading PDF…", "正在加载 PDF…", "Đang tải PDF…"),
    "pdf_previous": ("Previous page", "上一页", "Trang trước"),
    "pdf_next": ("Next page", "下一页", "Trang sau"),
    "pdf_page": ("Page", "页码", "Trang"),
    "pdf_zoom_out": ("Zoom out", "缩小", "Thu nhỏ"),
    "pdf_zoom_in": ("Zoom in", "放大", "Phóng to"),
    "trace_regions": ("Layout annotations", "版式标注", "Hiện khung bố cục"),
    "trace_page_sync": ("Sync pages", "翻页联动", "Đồng bộ trang"),
    "trace_source": ("Source page", "来源页", "Trang gốc"),
    "trace_merged": ("Merged", "合并", "Đã gộp"),
    "trace_merged_description": (
        "Merged from {count} source blocks",
        "由 {count} 个原始内容块合并",
        "Gộp từ {count} khối nội dung gốc",
    ),
    "pdf_fit_width": ("Fit width", "适应宽度", "Vừa chiều rộng"),
    "pdf_invalid": ("This PDF is damaged or invalid.", "PDF 已损坏或格式无效。", "Tệp PDF bị hỏng hoặc không hợp lệ."),
    "pdf_password": (
        "This PDF requires a password and cannot be previewed.",
        "此 PDF 需要密码，暂时无法预览。",
        "Không thể xem trước tệp PDF này vì cần có mật khẩu.",
    ),
    "pdf_load_failed": (
        "Could not load the PDF preview. Please upload the file again.",
        "PDF 预览加载失败，请重新上传文件。",
        "Không tải được bản xem trước PDF. Hãy tải tệp lên một lần nữa.",
    ),
    "empty_preview": ("No source document preview", "暂无源文档预览", "Chưa có bản xem trước tài liệu gốc"),
    "source_preview": ("Source document preview", "源文档预览", "Xem trước tài liệu gốc"),
    "ofd_preview_failed": (
        "Could not preview this OFD file. You can still try converting it.",
        "OFD 预览生成失败，仍可尝试解析该文件。",
        "Không thể xem trước tệp OFD này. Bạn vẫn có thể thử chuyển đổi tệp.",
    ),
    "html_preview_failed": (
        "Could not preview this HTML file. You can still try converting it.",
        "HTML 预览生成失败，仍可尝试解析该文件。",
        "Không thể xem trước tệp HTML này. Bạn vẫn có thể thử chuyển đổi tệp.",
    ),
    "mhtml_preview_failed": (
        "Could not preview this MHTML file. You can still try converting it.",
        "MHTML 预览生成失败，仍可尝试解析该文件。",
        "Không thể xem trước tệp MHTML này. Bạn vẫn có thể thử chuyển đổi tệp.",
    ),
    "epub_loading": ("Loading EPUB…", "正在加载 EPUB…", "Đang tải tệp EPUB…"),
    "epub_previous": ("Previous section", "上一节", "Phần trước"),
    "epub_next": ("Next section", "下一节", "Phần sau"),
    "epub_spine": ("Section", "章节", "Phần"),
    "epub_contents": ("Contents", "目录", "Mục lục"),
    "epub_preview_failed": (
        "Could not preview this EPUB file. You can still try converting it.",
        "EPUB 预览生成失败，仍可尝试解析该文件。",
        "Không thể xem trước tệp EPUB này. Bạn vẫn có thể thử chuyển đổi tệp.",
    ),
    "unsupported_preview": (
        "No source preview for this format",
        "该格式暂无源文档预览",
        "Chưa hỗ trợ xem trước tài liệu gốc ở định dạng này",
    ),
    "result_ready": ("Results are ready", "结果已生成", "Đã có kết quả"),
    "markdown": ("Markdown", "Markdown", "Markdown"),
    "outline_title": ("Contents", "目录", "Mục lục"),
    "outline_expand": ("Expand section", "展开章节", "Mở rộng mục"),
    "outline_collapse": ("Collapse section", "收起章节", "Thu gọn mục"),
    "json_view": ("JSON", "JSON", "JSON"),
    "download_results": ("Download results", "下载结果", "Tải kết quả"),
    "examples": ("Examples", "示例", "Ví dụ"),
    "preparing_download": ("Preparing…", "准备中…", "Đang chuẩn bị…"),
    "download_failed": (
        "{format} download failed: {error}",
        "{format} 下载失败：{error}",
        "Không thể tải xuống tệp {format}: {error}",
    ),
    "missing_download": (
        "No download file was received. Please try again.",
        "未获得下载文件，请重试。",
        "Không nhận được tệp tải xuống. Vui lòng thử lại.",
    ),
    "stale_download": (
        "The parsing result has changed. Please download again.",
        "解析结果已变更，请重新下载。",
        "Kết quả phân tích đã thay đổi. Vui lòng tải lại kết quả.",
    ),
    "office_close": ("Close", "关闭", "Đóng"),
    "office_sections": ("Sections", "章节", "Các phần"),
    "office_sections_hide": ("Hide the sections", "隐藏章节", "Ẩn danh sách các phần"),
    "office_panel_hide": ("Hide the panel", "隐藏面板", "Ẩn bảng điều khiển"),
    "office_error": ("The preview could not be shown.", "无法显示预览。", "Không thể hiển thị bản xem trước."),
    "office_error_file": ("This file could not be shown.", "无法显示该文件。", "Không thể hiển thị tệp này."),
    "office_error_damaged": (
        "This file is damaged and cannot be previewed.",
        "文件已损坏，无法预览。",
        "Tệp đã bị hỏng nên không thể xem trước.",
    ),
    "office_error_wrong_type": (
        "The file contents do not match the filename extension.",
        "文件内容与扩展名不符。",
        "Nội dung tệp không khớp với phần mở rộng của tên tệp.",
    ),
    "office_error_too_large": (
        "This file is too large to preview safely.",
        "文件过大，无法安全预览。",
        "Tệp quá lớn nên không thể xem trước một cách an toàn.",
    ),
    "office_error_too_compressed": (
        "The compression ratio is too high to preview this file safely.",
        "文件压缩比过高，无法安全预览。",
        "Tỷ lệ nén của tệp quá cao nên không thể xem trước một cách an toàn.",
    ),
    "office_error_too_many_entries": (
        "This file has too many parts to preview safely.",
        "文件包含的条目过多，无法安全预览。",
        "Tệp chứa quá nhiều thành phần nên không thể xem trước một cách an toàn.",
    ),
    "office_error_needs_converter": (
        "A converter required to preview this format is not installed.",
        "未安装预览此格式所需的转换器。",
        "Chưa cài công cụ chuyển đổi cần thiết để xem trước định dạng này.",
    ),
    "office_loading": ("Loading document…", "正在加载文档…", "Đang tải tài liệu…"),
    "office_error_office": (
        "Could not preview this document. You can still try converting it.",
        "文档预览失败，仍可尝试解析。",
        "Không thể xem trước tài liệu này. Bạn vẫn có thể thử chuyển đổi.",
    ),
    "office_prev": ("Previous slide", "上一张", "Trang chiếu trước"),
    "office_next": ("Next slide", "下一张", "Trang chiếu sau"),
    "office_slide_of": ("Slide {current} / {total}", "第 {current} / {total} 张", "Trang chiếu {current} / {total}"),
    "office_sheets": ("Sheets", "工作表", "Trang tính"),
    "office_zoom_fit": ("Fit to window", "适应窗口", "Vừa cửa sổ"),
    "office_zoom_in": ("Zoom in", "放大", "Phóng to"),
    "office_zoom_out": ("Zoom out", "缩小", "Thu nhỏ"),
    "office_fullscreen": ("Full screen", "全屏", "Toàn màn hình"),
    "office_fullscreen_exit": ("Exit full screen", "退出全屏", "Thoát chế độ toàn màn hình"),
    "status_idle_title": ("Waiting", "等待任务", "Đang chờ"),
    "status_idle_hint": (
        "Upload a file and start conversion.",
        "上传文件后开始转换。",
        "Tải tệp lên rồi chọn Chuyển đổi để bắt đầu.",
    ),
    "status_latest": ("Latest status", "最新状态", "Trạng thái mới nhất"),
    "status_step_prepare": ("Prepare", "准备请求", "Chuẩn bị"),
    "status_step_check": ("Check service", "检查服务", "Kiểm tra dịch vụ"),
    "status_step_submit": ("Submit", "提交任务", "Gửi tác vụ"),
    "status_step_queue": ("Queue", "排队", "Xếp hàng"),
    "status_step_process": ("Parse", "解析中", "Phân tích"),
    "status_step_download": ("Download", "下载结果", "Tải kết quả"),
    "status_step_outputs": ("Build outputs", "整理输出", "Tạo tệp đầu ra"),
    "status_step_done": ("Done", "完成", "Hoàn tất"),
    "status_step_failed": ("Failed", "失败", "Thất bại"),
    "preparing_request": ("Preparing request...", "正在准备请求…", "Đang chuẩn bị yêu cầu…"),
    "checking_server": ("Checking server status...", "正在检查服务状态…", "Đang kiểm tra trạng thái máy chủ…"),
    "preparing_file": ("Preparing file...", "正在准备文件…", "Đang chuẩn bị tệp…"),
    "submitting_task": ("Submitting task...", "正在提交任务…", "Đang gửi tác vụ…"),
    "queued_locally": ("Queued locally", "本地排队中", "Đang chờ trên máy này"),
    "queued_on_server": ("Queued on server", "服务端排队中", "Đang chờ trên máy chủ"),
    "processing_on_server": ("Processing on server...", "服务端解析中…", "Máy chủ đang xử lý…"),
    "service_recovering": ("Parse service is recovering...", "解析服务恢复中…", "Dịch vụ phân tích đang khôi phục…"),
    "service_recovery_failed": (
        "Parse service recovery failed",
        "解析服务恢复失败，请稍后重试",
        "Không thể khôi phục dịch vụ phân tích. Vui lòng thử lại sau.",
    ),
    "task_execution_timeout": ("Task execution timed out", "任务执行超时", "Đã hết thời gian chờ thực hiện tác vụ"),
    "worker_restarted": (
        "Worker was replaced; please retry",
        "解析服务已重启，请重试本次任务",
        "Tiến trình xử lý đã được thay thế. Vui lòng thử lại.",
    ),
    "processing_elapsed": (
        "Processing on server ({elapsed}s)",
        "服务端解析中（{elapsed} 秒）",
        "Máy chủ đang xử lý ({elapsed} giây)",
    ),
    "downloading_result": (
        "Task completed, downloading result...",
        "任务已完成，正在下载结果…",
        "Tác vụ đã hoàn tất. Đang tải kết quả…",
    ),
    "processing_output": ("Preparing outputs...", "正在整理输出…", "Đang chuẩn bị tệp đầu ra…"),
    "completed": ("Completed", "已完成", "Đã hoàn tất"),
    "completed_elapsed": ("Completed ({elapsed}s)", "已完成（{elapsed} 秒）", "Đã hoàn tất ({elapsed} giây)"),
    "failed": ("Failed: {error}", "失败：{error}", "Thất bại: {error}"),
    "missing_input": ("input file does not exist", "输入文件不存在", "Tệp đầu vào không tồn tại."),
    "unsupported_input": (
        "unsupported file type '.{suffix}'",
        "不支持的文件类型 '.{suffix}'",
        "Không hỗ trợ loại tệp '.{suffix}'",
    ),
    "invalid_tier": ("Invalid tier slider position", "解析档位无效", "Vị trí thanh trượt chọn mức phân tích không hợp lệ"),
    # 仅翻译 WebUI 自有的已知错误，保留服务端原始详情。
    "no_input": ("No input file", "未选择文件", "Bạn chưa chọn tệp."),
    "image_page_count_failed": (
        "Could not determine the page count after splitting the image.",
        "无法读取图片拆页后的页数。",
        "Không xác định được số trang sau khi chia ảnh thành nhiều trang.",
    ),
    "source_expired": (
        "Source preparation has expired",
        "文件准备结果已过期",
        "Bản tạm của tệp gốc đã hết hạn. Hãy chọn lại tệp.",
    ),
    "source_mismatch": (
        "Source identity does not match uploaded file",
        "源文件标识与上传的文件不一致",
        "Mã định danh của tệp gốc không khớp với tệp đã tải lên.",
    ),
    "invalid_source_id": (
        "Invalid prepared source identity",
        "准备的源文件标识无效",
        "Mã định danh của tệp đã chuẩn bị không hợp lệ.",
    ),
    "source_outside_root": (
        "Prepared source escapes source root",
        "准备的源文件超出源文件根目录",
        "Tệp đã chuẩn bị nằm ngoài thư mục gốc chứa tệp nguồn.",
    ),
    "source_outside_dir": (
        "Prepared file escapes source directory",
        "准备的文件超出源文件目录",
        "Tệp đã chuẩn bị nằm ngoài thư mục chứa tệp nguồn.",
    ),
    "invalid_source_pages": (
        "Invalid prepared source page count",
        "准备的源文件页数无效",
        "Số trang của tệp đã chuẩn bị không hợp lệ.",
    ),
    "service_unavailable": ("Parse service is unavailable", "解析服务不可用", "Dịch vụ phân tích hiện không khả dụng."),
    "server_task_failed": ("server task failed", "服务端任务失败", "Tác vụ trên máy chủ đã thất bại."),
    "server_task_canceled": ("server task canceled", "服务端任务已取消", "Tác vụ trên máy chủ đã bị hủy."),
    "server_tier_missing": (
        "Tier '{tier}' is not available in the configured V1 API server",
        "当前 V1 API 服务不提供解析等级“{tier}”",
        "Máy chủ API V1 đã thiết lập không hỗ trợ mức phân tích '{tier}'.",
    ),
    "unsupported_tier": ("Unsupported parse tier: {tier}", "不支持的解析等级：{tier}", "Không hỗ trợ mức phân tích {tier}."),
    "no_parsed_document": ("No parsed document is available", "暂无已解析的文档", "Chưa có tài liệu nào được phân tích."),
    "invalid_artifact": (
        "Invalid Gradio artifact state",
        "Gradio 结果状态无效",
        "Trạng thái kết quả của Gradio không hợp lệ.",
    ),
    "invalid_artifact_stem": (
        "Invalid Gradio artifact stem",
        "Gradio 输出文件的基本名称无效",
        "Tên tệp đầu ra của Gradio không hợp lệ.",
    ),
    "invalid_preview_page": ("Invalid initial preview page", "预览起始页无效", "Trang xem trước đầu tiên không hợp lệ."),
    "missing_base_url": (
        "HTML rendering requires the current Gradio HTTP base URL",
        "渲染 HTML 需要当前 Gradio 服务的 HTTP 基础地址",
        "Cần URL cơ sở HTTP của Gradio hiện tại để tạo nội dung HTML.",
    ),
    "markdown_preview": ("Markdown preview", "Markdown 预览", "Xem trước Markdown"),
    "ofd_preview": ("OFD preview", "OFD 预览", "Xem trước OFD"),
    "html_preview": ("HTML preview", "HTML 预览", "Xem trước HTML"),
    "mhtml_preview": ("MHTML preview", "MHTML 预览", "Xem trước MHTML"),
}


def translations() -> dict[str, dict[str, str]]:
    """为原生组件提供命名空间词典，中文地区统一使用简体中文。"""
    english = {f"mineru.{key}": texts[0] for key, texts in MESSAGES.items()}
    chinese = {f"mineru.{key}": texts[1] for key, texts in MESSAGES.items()}
    vietnamese = {f"mineru.{key}": texts[2] for key, texts in MESSAGES.items()}
    return {"en": english, "zh": chinese, "zh-CN": chinese, "zh-TW": chinese, "vi": vietnamese, "vi-VN": vietnamese}


def localized_text(key: str, **values: object) -> str:
    """为文本叶节点生成多语言标记；参数只作为转义后的普通文本插入。"""
    return _localized_span(key, *(template.format(**values) for template in MESSAGES[key]))


def _localized_span(key: str, english: str, chinese: str, vietnamese: str) -> str:
    """统一转义标记属性与可见文字，避免错误详情成为活动 HTML。"""
    return (
        f'<span data-mineru-i18n-key="{html.escape(key, quote=True)}"'
        f' data-mineru-i18n-en="{html.escape(english, quote=True)}"'
        f' data-mineru-i18n-vi="{html.escape(vietnamese, quote=True)}"'
        f' data-mineru-i18n-zh="{html.escape(chinese, quote=True)}">{html.escape(chinese)}</span>'
    )


def _message_texts(message: str) -> tuple[str, str, str]:
    """按固定消息及已知参数模板翻译应用提示，未知详情保留原文。"""
    for texts in MESSAGES.values():
        if message in texts:
            return texts
    if message.startswith("Failed: "):
        return tuple(template.format(error=detail) for template, detail in zip(MESSAGES["failed"], _message_texts(message[8:])))
    for prefix in ("tier_unavailable: ", "page_range_invalid: "):
        if message.startswith(prefix):
            return tuple(prefix + detail for detail in _message_texts(message[len(prefix) :]))
    patterns = (
        (r"Tier '(?P<tier>[^']+)' is not available in the configured V1 API server", "server_tier_missing"),
        (r"Unsupported parse tier: (?P<tier>\S+)", "unsupported_tier"),
        (r"Processing on server \((?P<elapsed>[\d.]+)s\)", "processing_elapsed"),
        (r"Completed \((?P<elapsed>[\d.]+)s\)", "completed_elapsed"),
        (r"unsupported file type '\.(?P<suffix>[^']*)'", "unsupported_input"),
        (r"单次最多解析 (?P<limit>\d+) 页，当前选择了 (?P<count>\d+) 页。", "page_limit_exceeded"),
    )
    for pattern, key in patterns:
        if match := re.fullmatch(pattern, message):
            values = match.groupdict()
            english, chinese, vietnamese = MESSAGES[key]
            vi_values = values
            if "elapsed" in values:
                vi_values = {**values, "elapsed": values["elapsed"].replace(".", ",")}
            return english.format(**values), chinese.format(**values), vietnamese.format(**vi_values)
    for key in ("queued_locally", "queued_on_server"):
        english, chinese, vietnamese = MESSAGES[key]
        if message.startswith(english) and set(message[len(english) :]) <= {"."}:
            dots = message[len(english) :]
            return message, chinese + dots, vietnamese + dots
    return message, message, message


def localized_message(message: str) -> str:
    """保持后端状态协议不变，只在生成界面 HTML 时附加多语言显示。"""
    return _localized_span("status_message", *_message_texts(message))


def preview_placeholder(key: str) -> str:
    """保留预览占位容器，只对内部文字应用本地化。"""
    return f'<div class="mineru-kit-empty-preview">{localized_text(key)}</div>'


__all__ = ["MESSAGES", "localized_message", "localized_text", "preview_placeholder", "translations"]
