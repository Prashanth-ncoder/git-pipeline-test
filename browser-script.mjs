import { chromium } from '@playwright/test';
import fs from 'fs';

(async () => {
  // Launch browser in headless mode
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();

  try {
    // Navigate to the URL
    console.log('Opening https://devnext.136-68-232-62.sslip.io...');
    await page.goto('https://devnext.136-68-232-62.sslip.io', { waitUntil: 'networkidle' });

    console.log('Page loaded successfully');
    console.log('Page title:', await page.title());
    
    // Wait a moment for page to fully load
    await page.waitForTimeout(1000);

    // Look for GitHub link/button and click it
    console.log('Looking for GitHub link...');
    
    // Try multiple selectors for GitHub button/link
    const githubSelectors = [
      'a:has-text("GitHub")',
      'button:has-text("GitHub")',
      '[href*="github"]',
      'text=GitHub',
      '[data-testid*="github"]',
      'a[href*="github"]',
    ];

    let clicked = false;
    for (const selector of githubSelectors) {
      try {
        const element = page.locator(selector).first();
        if (await element.isVisible({ timeout: 1000 })) {
          console.log(`✓ Found GitHub element with selector: ${selector}`);
          const href = await element.getAttribute('href');
          console.log(`✓ GitHub link href: ${href}`);
          await element.click();
          clicked = true;
          
          // Wait for navigation
          await page.waitForNavigation({ waitUntil: 'networkidle', timeout: 5000 }).catch(() => {});
          console.log('✓ GitHub link clicked successfully!');
          console.log('Current URL:', page.url());
          break;
        }
      } catch (e) {
        // Continue to next selector
      }
    }

    if (!clicked) {
      console.log('✗ Could not find GitHub link. Analyzing page content...');
      
      // Get all links on the page
      const links = await page.locator('a').all();
      console.log(`Found ${links.length} links on the page:`);
      
      for (let i = 0; i < Math.min(10, links.length); i++) {
        const text = await links[i].textContent();
        const href = await links[i].getAttribute('href');
        console.log(`  - "${text?.trim()}" -> ${href}`);
      }
    }

    // Take a screenshot
    await page.screenshot({ path: '/workspace/git-pipeline-test/screenshot.png' });
    console.log('\n✓ Screenshot saved to screenshot.png');
    
  } catch (error) {
    console.error('✗ Error:', error.message);
  } finally {
    await browser.close();
  }
})();
