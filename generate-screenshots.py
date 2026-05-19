#!/usr/bin/env python3
import asyncio
import os
from playwright.async_api import async_playwright

async def main():
    # 创建截图目录
    screenshots_dir = "/Users/bytedance/Documents/vsCode/appstore-screenshots"
    os.makedirs(screenshots_dir, exist_ok=True)

    html_file = "file:///Users/bytedance/Documents/vsCode/screenshot-generator.html"

    print("🚀 启动浏览器...")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        print("📄 打开页面...")
        await page.goto(html_file)
        await asyncio.sleep(2)  # 等待页面加载

        # 获取所有 wrapper 元素
        wrappers = await page.query_selector_all('.wrapper')

        print(f"📸 发现 {len(wrappers)} 张截图，开始截取...")

        for i, wrapper in enumerate(wrappers):
            # 滚动到该元素
            await wrapper.scroll_into_view_if_needed()
            await asyncio.sleep(0.5)

            # 截图
            filename = f"{screenshots_dir}/screenshot-{i+1}.png"
            await wrapper.screenshot(path=filename)
            print(f"✅ 已保存: screenshot-{i+1}.png")

        print(f"\n🎉 全部完成！截图保存在: {screenshots_dir}")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
