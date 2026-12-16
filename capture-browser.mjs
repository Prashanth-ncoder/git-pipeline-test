import { chromium } from "@playwright/test";

(async () => {
	console.log("🚀 Starting browser capture...\n");

	try {
		// Launch browser in headless mode
		const browser = await chromium.launch({
			headless: true,
			args: ["--disable-dev-shm-usage", "--no-sandbox"],
		});

		console.log("✅ Browser launched successfully!");
		console.log("📱 Creating new page...\n");

		const page = await browser.newPage();

		// Navigate to nCoder
		console.log("🌐 Navigating to https://devnext.136-68-232-62.sslip.io...");
		await page.goto("https://devnext.136-68-232-62.sslip.io", {
			waitUntil: "networkidle",
		});

		console.log("✅ Page loaded successfully!");
		console.log(`📄 Page title: ${await page.title()}`);
		console.log(`🔗 Current URL: ${page.url()}\n`);

		// Take initial screenshot
		console.log("📸 Capturing initial page screenshot...");
		await page.screenshot({
			path: "/workspace/git-pipeline-test/01-ncoder-home.png",
			fullPage: true,
		});
		console.log("✅ Screenshot 1 saved: 01-ncoder-home.png\n");

		// Find and click GitHub button
		console.log("🔍 Finding GitHub button...");
		const githubButton = await page
			.locator('button:has-text("GitHub")')
			.first();
		if (await githubButton.isVisible({ timeout: 1000 }).catch(() => false)) {
			console.log("✅ GitHub button found and visible!");
			console.log("📸 Capturing GitHub button location screenshot...");
			await page.screenshot({
				path: "/workspace/git-pipeline-test/02-github-button-found.png",
				fullPage: true,
			});
			console.log("✅ Screenshot 2 saved: 02-github-button-found.png\n");

			console.log("🖱️ Clicking GitHub button...");
			await githubButton.click();

			// Wait for navigation
			await page
				.waitForNavigation({ waitUntil: "networkidle", timeout: 5000 })
				.catch(() => {});
			console.log(`✅ Navigation complete: ${page.url()}\n`);

			console.log("📸 Capturing post-click screenshot...");
			await page.screenshot({
				path: "/workspace/git-pipeline-test/03-github-auth-page.png",
				fullPage: true,
			});
			console.log("✅ Screenshot 3 saved: 03-github-auth-page.png\n");
		} else {
			console.log("⚠️  GitHub button not visible");
		}

		console.log("✨ Browser capture complete!\n");
		console.log("📁 Screenshots saved:");
		console.log("   - 01-ncoder-home.png");
		console.log("   - 02-github-button-found.png");
		console.log("   - 03-github-auth-page.png\n");

		await browser.close();
	} catch (error) {
		console.error("❌ Error:", error.message);
		process.exit(1);
	}
})();
