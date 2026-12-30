// 在使用 vi-VN 的 WebUI 页面用 playwright-cli run-code --filename 执行。仅使用本地 HTML 样本。
async (page) => {
    const check = (condition, message) => {
        if (!condition) throw Error(message);
    };
    const tab = await page.context().newPage();
    try {
        await tab.goto(page.url());
        const convert = tab.getByRole("button", { name: "Chuyển đổi", exact: true });
        await convert.waitFor();
        check(await tab.locator("html").getAttribute("lang") === "vi", "Wrong page language");
        check(await convert.isDisabled(), "Convert enabled before upload");
        // 保留英文标题，避免把正文中碰巧和界面标签同名的词也翻译掉。
        const html = '<!doctype html><meta charset="utf-8"><h1>Tiếng Việt có dấu</h1>' +
            '<p>Đà Nẵng</p><h2>Contents</h2><p>Đặng Thị Hương</p><h1>Clear</h1><p>Hà Nội</p>';
        await tab.locator("input[type=file]").first().setInputFiles({
            name: "Mục lục # 01.html", mimeType: "text/html", buffer: Buffer.from(html),
        });
        await tab.locator('iframe.mineru-source-frame[title="Xem trước HTML"]').waitFor();
        await convert.click();
        const result = tab.frameLocator('iframe.mineru-rendered-html-frame[title="Xem trước Markdown"]');
        const toggle = result.getByRole("button", { name: "Mục lục", exact: true });
        await toggle.waitFor({ timeout: 30000 });
        check(await toggle.innerText() === "Mục lục", "Untranslated contents label");
        const panel = result.locator(".mineru-outline-panel");
        if (!(await panel.isVisible())) await toggle.click();
        await panel.waitFor();
        const titles = await panel.locator(".mineru-outline-link").allTextContents();
        check(titles.join("|") === "Tiếng Việt có dấu|Contents|Clear", "Source headings changed");
        await panel.getByRole("button", { name: "Thu gọn mục", exact: true }).click();
        await panel.getByRole("button", { name: "Mở rộng mục", exact: true }).click();
        await toggle.click();
        const content = await result.locator("article").innerText();
        check(content.includes("Đặng Thị Hương"), "Vietnamese text changed");
        check(await tab.evaluate(() => document.documentElement.scrollWidth <= innerWidth), "Horizontal overflow");
        const clear = tab.getByRole("button", { name: "Đặt lại", exact: true });
        // 在窄屏下先离开结果 iframe，避免平滑滚动期间把点击送到目录栏。
        await clear.evaluate(button => button.scrollIntoView({ block: "center", behavior: "instant" }));
        await clear.click();
        await tab.locator(".mineru-rendered-html-frame").waitFor({ state: "detached" });
        check(await convert.isDisabled(), "Stale file after reset");
    } finally {
        await tab.close();
    }
}
