import { chromium } from '@playwright/test';

(async () => {
  console.log('🚀 Launching browser in headed mode...');
  
  // Launch browser in headed mode (visible)
  const browser = await chromium.launch({ 
    headless: false,
    args: ['--disable-dev-shm-usage']
  });
  
  const page = await browser.newPage();

  try {
    // Navigate to nCoder
    console.log('📱 Opening https://devnext.136-68-232-62.sslip.io...');
    await page.goto('https://devnext.136-68-232-62.sslip.io', { 
      waitUntil: 'networkidle' 
    });

    console.log('✅ Browser opened and page loaded!');
    console.log('📄 Page title:', await page.title());
    console.log('\n💡 Browser will stay open. Close it manually when done.');
    
    // Keep the browser open indefinitely
    await new Promise(() => {});
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    await browser.close();
  }
})();
