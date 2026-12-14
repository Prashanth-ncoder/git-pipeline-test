import { chromium } from '@playwright/test';

(async () => {
  // Launch browser
  const browser = await chromium.launch({ headless: false });
  const page = await browser.newPage();

  try {
    // Navigate to the URL
    console.log('Opening https://devnext.136-68-232-62.sslip.io...');
    await page.goto('https://devnext.136-68-232-62.sslip.io', { waitUntil: 'networkidle' });

    // Wait a moment for page to fully load
    await page.waitForTimeout(2000);

    // Look for GitHub link/button and click it
    console.log('Looking for GitHub link...');
    
    // Try multiple selectors for GitHub button/link
    const githubSelectors = [
      'a:has-text("GitHub")',
      'button:has-text("GitHub")',
      '[href*="github"]',
      'text=GitHub',
    ];

    let clicked = false;
    for (const selector of githubSelectors) {
      try {
        const element = page.locator(selector).first();
        if (await element.isVisible({ timeout: 1000 })) {
          console.log(`Found GitHub element with selector: ${selector}`);
          await element.click();
          clicked = true;
          break;
        }
      } catch (e) {
        // Continue to next selector
      }
    }

    if (clicked) {
      console.log('GitHub link clicked successfully!');
      // Keep browser open for a few seconds to see the result
      await page.waitForTimeout(3000);
    } else {
      console.log('Could not find GitHub link. Available page content:');
      console.log(await page.content());
    }
  } catch (error) {
    console.error('Error:', error.message);
  } finally {
    await browser.close();
  }
})();
