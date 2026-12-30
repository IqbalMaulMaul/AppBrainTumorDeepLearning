import { chromium } from '@playwright/test'
import fs from 'node:fs/promises'
import path from 'node:path'

const root = path.resolve('..')
const browser = await chromium.launch({ channel: 'chrome', headless: true })
const sizes = [[1440, 1000], [1024, 768], [820, 1180], [768, 1024], [390, 844], [375, 812], [844, 390]]
const checks = []
try {
  for (const [width, height] of sizes) {
    const page = await browser.newPage({ viewport: { width, height } })
    await page.goto('http://127.0.0.1:5173')
    await page.getByRole('status').filter({ hasText: '2/2 model siap' }).waitFor()
    await page.evaluate(() => document.fonts.ready)
    const result = await page.evaluate(() => {
      const rgb = text => text.match(/[\d.]+/g)?.slice(0, 3).map(Number)
      const luminance = color => color.map(value => value / 255).map(value => value <= .04045 ? value / 12.92 : ((value + .055) / 1.055) ** 2.4).reduce((total, value, i) => total + value * [.2126, .7152, .0722][i], 0)
      const contrastFailures = []
      for (const element of document.querySelectorAll('body *')) {
        if (['SCRIPT', 'STYLE', 'SVG', 'PATH'].includes(element.tagName)) continue
        if (!Array.from(element.childNodes).some(node => node.nodeType === Node.TEXT_NODE && node.textContent.trim().length > 1)) continue
        const rect = element.getBoundingClientRect()
        const style = getComputedStyle(element)
        if (!rect.width || !rect.height || Number.parseFloat(style.fontSize) === 0 || element.closest('[hidden],button:disabled,fieldset:disabled,.sr-only,.skip-link,svg')) continue
        let parent = element
        let background
        while (parent && !background) {
          const value = getComputedStyle(parent).backgroundColor
          if (!value.endsWith(', 0)') && value !== 'transparent') background = rgb(value)
          parent = parent.parentElement
        }
        const foreground = rgb(style.color)
        if (!foreground) continue
        const a = luminance(foreground), b = luminance(background || [255, 255, 255])
        const ratio = (Math.max(a, b) + .05) / (Math.min(a, b) + .05)
        const large = Number.parseFloat(style.fontSize) >= 24 || (Number.parseFloat(style.fontSize) >= 18.66 && Number(style.fontWeight) >= 700)
        if (ratio + .01 < (large ? 3 : 4.5)) contrastFailures.push({ element: element.className, text: element.textContent.trim().slice(0, 55), ratio: Number(ratio.toFixed(2)) })
      }
      return { horizontal_overflow: document.documentElement.scrollWidth > innerWidth, contrast_failures: contrastFailures }
    })
    await page.screenshot({ path: path.join(root, `evidence/screenshots/responsive-${width}x${height}.png`), fullPage: true, animations: 'disabled' })
    checks.push({ width, height, ...result })
    await page.close()
  }
  const keyboardPage = await browser.newPage()
  await keyboardPage.goto('http://127.0.0.1:5173')
  await keyboardPage.keyboard.press('Tab')
  const skipLinkFocused = await keyboardPage.locator('.skip-link').evaluate(element => element === document.activeElement)
  await keyboardPage.emulateMedia({ reducedMotion: 'reduce' })
  const transition = await keyboardPage.locator('.primary-button').evaluate(element => getComputedStyle(element).transitionDuration)
  const report = { checked_at: new Date().toISOString(), scope: 'Idle page: viewport overflow and computed text contrast. Keyboard skip link and reduced motion. Functional flows tested separately.', checks, skip_link_focused: skipLinkFocused, reduced_motion_transition_duration: transition }
  await fs.writeFile(path.join(root, 'evidence/test_results/layout_checks.json'), JSON.stringify(report, null, 2))
  console.log(JSON.stringify(report, null, 2))
  if (!skipLinkFocused || transition !== '0s' || checks.some(row => row.horizontal_overflow || row.contrast_failures.length)) process.exitCode = 1
} finally {
  await browser.close()
}
