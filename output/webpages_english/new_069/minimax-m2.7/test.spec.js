const { test, expect } = require('@playwright/test');

test('JSON formatter page loads correctly', async ({ page }) => {
    const errors = [];
    page.on('console', msg => {
        if (msg.type() === 'error') {
            errors.push(msg.text());
        }
    });
    
    await page.goto('file:///workspace/index.html');
    await page.waitForLoadState('domcontentloaded');
    
    await expect(page).toHaveTitle('JSON Formatter & Validator');
    await expect(page.locator('.logo-text')).toBeVisible();
    await expect(page.locator('#jsonInput')).toBeVisible();
    await expect(page.locator('#jsonOutput')).toBeVisible();
    await expect(page.locator('.mode-toggle')).toBeVisible();
    
    await page.click('#sampleBtn');
    await page.waitForTimeout(200);
    
    const outputText = await page.locator('#jsonOutput').textContent();
    expect(outputText.length).toBeGreaterThan(0);
    
    const errorBar = page.locator('.error-bar');
    const errorBarClass = await errorBar.getAttribute('class');
    expect(errorBarClass).not.toContain('show');
    
    expect(errors).toHaveLength(0);
});
