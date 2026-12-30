const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const messages = JSON.parse(fs.readFileSync(0, "utf8"));
// 加载实际产品脚本，语言用独立浏览器环境提供，不复制翻译或状态算法。
const resource = (name) => fs.readFileSync(path.join(__dirname, "../../webui/mineru_webui/resources/", name), "utf8");
for (const [languages, language, expected] of [
    [["zh-CN"], "zh-CN", "zh"], [["zh-TW"], "zh-TW", "zh"], [["zh-HK"], "zh-HK", "zh"],
    [["vi"], "en", "vi"], [["vi-VN", "zh-CN"], "en-US", "vi"], [[], "VI-vn", "vi"],
    [["en-GB", "vi-VN"], "vi-VN", "en"], [["vietnamese"], "vi-VN", "en"],
    [["en-US"], "en-US", "en"], [["ja-JP", "zh-CN"], "ja-JP", "en"], [[], "", "en"], [[], "zh-CN", "zh"],
]) {
    const context = vm.createContext({ navigator: { languages, language }, window: {} });
    const i18n = vm.runInContext(resource("gradio_i18n.js"), context)(messages);
    context.window.__mineruI18n = i18n;
    assert.equal(i18n.resolveLocale(), expected);
    assert.equal(i18n.text("force_ocr_info"), messages.force_ocr_info[{ en: 0, zh: 1, vi: 2 }[expected]]);
    assert.ok(i18n.text("failed", { error: "$& 文件.pdf" }).includes("$& 文件.pdf"));
    if (expected === "vi") {
        assert.equal(i18n.text("header_title"), "MinerU 4 – Trích xuất nội dung tài liệu");
        assert.equal(i18n.message("解析结果已变更，请重新下载。"), "Kết quả phân tích đã thay đổi. Vui lòng tải lại kết quả.");
        assert.equal(i18n.text("page_first", { count: 5 }), "5 trang đầu");
        assert.equal(i18n.text("office_slide_of", { current: 2, total: 8 }), "Trang chiếu 2 / 8");
        assert.equal(i18n.text("epub_contents"), "Mục lục");
        assert.equal(i18n.text("trace_source"), "Trang gốc");
        assert.equal(i18n.text("trace_merged_description", { count: 3 }), "Gộp từ 3 khối nội dung gốc");
        assert.equal(i18n.text("pdf_next"), "Trang sau");
        assert.equal(i18n.text("office_error_file"), "Không thể hiển thị tệp này.");
        assert.equal(i18n.text("office_sections_hide"), "Ẩn danh sách các phần");
        const nodes = ["Force OCR", "解析等级：standard（高）（当前服务不可用）", "Convert", "Clear"]
            .map(textContent => ({textContent}));
        const attrs = new Map([["data-mineru-i18n-key", "download_results"], ["data-mineru-i18n-attr", "title aria-label"]]);
        const icon = {
            hasAttribute: key => attrs.has(key), getAttribute: key => attrs.get(key),
            setAttribute: (key, value) => attrs.set(key, value),
        };
        context.document = {
            documentElement: { lang: "en" },
            createTreeWalker() {
                const remaining = [...nodes];
                return { nextNode: () => remaining.shift() };
            },
        };
        context.NodeFilter = { SHOW_TEXT: 4 };
        i18n.localize({ querySelectorAll: selector => selector === "[data-mineru-i18n-key]" ? [icon] : [{}] });
        assert.equal(context.document.title, i18n.text("header_title"));
        assert.equal(attrs.get("title"), "Tải kết quả");
        assert.equal(attrs.get("aria-label"), "Tải kết quả");
        assert.equal(context.document.documentElement.lang, "vi");
        assert.deepEqual(nodes.map(node => node.textContent), [
            "Buộc dùng OCR", "Mức phân tích: standard (cao) (không khả dụng trên máy chủ này)", "Chuyển đổi", "Đặt lại",
        ]);
    }
    const range = vm.runInContext(resource("gradio_page_range.js")
        .replace("__MINERU_PAGE_RANGE_MODEL__", resource("gradio_page_range_model.js")), context);
    const out = range(["flash", "standard"], ["csv"], ["png"], 20, "/test.pdf", 1,
        JSON.stringify({ path: "/test.pdf", page_count: 10 }), "{}", "{}",
        JSON.stringify({ tier: "standard", locked: false }), "/test.pdf");
    assert.equal(out[2], "1-10");
    assert.ok(out[1].includes(i18n.text("page_limit", { count: 20 })));
    assert.equal(out[7].props.selected_tier, "standard");
    assert.equal(out[7].props.locked, false);
    assert.ok(!out[1].includes("<strong>"));
    assert.ok(!out[1].includes(i18n.text("start_page")));
    assert.ok(!out[1].includes(i18n.text("end_page")));
    for (const [position, tier] of ["flash", "basic", "standard", "advanced"].entries()) {
        const labels = {
            zh: ["flash · 极速", "basic · 中", "standard · 高", "advanced · 极高"],
            en: ["flash", "basic · medium", "standard · high", "advanced · xhigh"],
            vi: ["flash · siêu nhanh", "basic · trung bình", "standard · cao", "advanced · rất cao"],
        }[expected];
        const result = range(["flash", "basic", "standard", "advanced"], ["csv"], ["png"], null, null, position,
            "{}", "{}", "{}", JSON.stringify({ tier, locked: false }), "");
        assert.equal(result[7].props.selected_tier, tier);
        assert.equal(i18n.text(`tier_compact_${tier}`), labels[position]);
    }
    const download = vm.runInContext(resource("gradio_download.js"), context);
    const formats = [["html", "HTML"]];
    download("activate", formats, "", "", "run");
    const [token, busy] = download("begin", formats, "html", "HTML", "run");
    assert.ok(busy.value.includes(i18n.text("preparing_download")));
    const [, failure] = download("complete", formats, "html", "HTML", null,
        JSON.stringify({ request: token, error: '<script>external error</script>' }), "run");
    assert.ok(failure.includes("&lt;script&gt;external error&lt;/script&gt;"));
    assert.ok(!failure.includes("<script>"));
    assert.ok(failure.includes({ en: "download failed", zh: "下载失败", vi: "Không thể tải xuống tệp HTML" }[expected]));
    assert.equal(download("reset", formats)[4].value, "HTML");
}
