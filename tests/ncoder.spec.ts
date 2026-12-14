import { test, expect } from '@playwright/test';

test('should load nCoder home page', async ({ page }) => {
  await page.goto('/');

  // Check page title
  await expect(page).toHaveTitle('nCoder');

  // Check page URL
  expect(page.url()).toContain('devnext.136-68-232-62.sslip.io');

  console.log('✅ Page loaded successfully');
});

test('should find GitHub button', async ({ page }) => {
  await page.goto('/');

  // Find GitHub button
  const githubButton = page.locator('button:has-text("GitHub")').first();

  // Check button is visible
  await expect(githubButton).toBeVisible();

  console.log('✅ GitHub button found');
});

test('should click GitHub button', async ({ page }) => {
  await page.goto('/');

  // Find and click GitHub button
  const githubButton = page.locator('button:has-text("GitHub")').first();
  await githubButton.click();

  // Wait for navigation
  await page.waitForNavigation({ waitUntil: 'networkidle', timeout: 5000 }).catch(() => {});

  console.log('✅ GitHub button clicked');
});

test('should capture page screenshot', async ({ page }) => {
  await page.goto('/');

  // Take screenshot
  await page.screenshot({ path: 'test-screenshot.png' });

  console.log('✅ Screenshot captured');
});
