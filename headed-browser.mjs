import { chromium } from '@playwright/test';
import { spawn } from 'child_process';

(async () => {
  console.log('🚀 Starting browser in headed mode with DISPLAY...\n');
  
  try {
    // Launch browser in headed mode
    const browser = await chromium.launch({ 
      headless: false,
      args: [
        '--disable-dev-shm-usage',
        '--no-sandbox',
        '--disable-setuid-sandbox',
        '--disable-gpu',
        '--disable-web-resources',
      ]
    });
    
    console.log('✅ Browser launched successfully!');
    console.log('📱 Creating new page...\n');
    
    const page = await browser.newPage();
    
    // Navigate to nCoder
    console.log('🌐 Navigating to https://devnext.136-68-232-62.sslip.io...');
    await page.goto('https://devnext.136-68-232-62.sslip.io', { 
      waitUntil: 'networkidle' 
    });

    console.log('✅ Page loaded successfully!');
    console.log(`📄 Page title: ${await page.title()}`);
    console.log(`🔗 Current URL: ${page.url()}\n`);
    
    // Wait 10 seconds then take screenshot and close
    console.log('📸 Waiting 10 seconds then taking screenshot...');
    await page.waitForTimeout(10000);
    
    // Take screenshot
    await page.screenshot({ path: '/workspace/git-pipeline-test/headed-screenshot.png', fullPage: true });
    console.log('✅ Screenshot saved!\n');
    
    // Get page info
    const title = await page.title();
    const url = page.url();
    const content = await page.content();
    
    console.log('📊 Page Information:');
    console.log(`   Title: ${title}`);
    console.log(`   URL: ${url}`);
    console.log(`   Content length: ${content.length} bytes\n`);
    
    console.log('🔍 Finding GitHub button...');
    const githubButton = await page.locator('button:has-text("GitHub")').first();
    if (await githubButton.isVisible({ timeout: 1000 }).catch(() => false)) {
      console.log('✅ GitHub button found and visible!');
      console.log('🖱️ Clicking GitHub button...');
      await githubButton.click();
      await page.waitForNavigation({ waitUntil: 'networkidle', timeout: 5000 }).catch(() => {});
      console.log(`✅ Navigation complete: ${page.url()}\n`);
      await page.screenshot({ path: '/workspace/git-pipeline-test/after-github-click.png', fullPage: true });
      console.log('✅ Screenshot after clicking GitHub saved!');
    }
    
    console.log('\n✨ Browser session complete!\n');
    await browser.close();
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    console.error(error.stack);
    process.exit(1);
  }
})();
