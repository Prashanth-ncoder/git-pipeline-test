import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  fullyParallel: false,
  forbidOnly: false,
  retries: 0,
  workers: 1,

  reporter: [
    ['html'],
    ['list'],
  ],

  use: {
    baseURL: 'https://devnext.136-68-232-62.sslip.io',
    trace: 'on',
    screenshot: 'on',
    video: 'on',  // Record video of every test
    // headless: true is default (no visible browser in cloud)
  },

  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
  ],
});
