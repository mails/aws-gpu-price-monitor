const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');

async function main() {
    // 创建截图目录
    const screenshotsDir = '/Users/bytedance/Documents/vsCode/appstore-screenshots';
    if (!fs.existsSync(screenshotsDir)) {
        fs.mkdirSync(screenshotsDir, { recursive: true });
    }

    const htmlFile = 'file:///Users/bytedance/Documents/vsCode/screenshot-generator.html';

    console.log('🚀 Launching browser...');

    const browser = await puppeteer.launch({ headless: false });
    const page = await browser.newPage();

    console.log('📄 Loading page...');
    await page.goto(htmlFile, { waitUntil: 'networkidle0' });
    await page.waitForTimeout(2000);

    const wrappers = await page.$$('.wrapper');
    console.log(`📸 Found ${wrappers.length} screenshots, capturing...`);

    for (let i = 0; i < wrappers.length; i++) {
        const wrapper = wrappers[i];
        await wrapper.scrollIntoViewIfNeeded();
        await page.waitForTimeout(500);

        const filename = path.join(screenshotsDir, `screenshot-${i+1}.png`);
        await wrapper.screenshot({ path: filename });
        console.log(`✅ Saved: screenshot-${i+1}.png`);
    }

    console.log(`\n🎉 All done! Screenshots saved in: ${screenshotsDir}`);
    await browser.close();
}

main().catch(console.error);
