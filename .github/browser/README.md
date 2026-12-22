## Dashboard checks

GitHub Actions opens the dashboard in Chromium at 1440 and 375 pixels. It checks the initial view with axe-core, tests keyboard focus and checks for horizontal overflow before and after an interaction.

Select South, reset the filter and verify the threshold overlap.

To reproduce the checks with Node.js 24, run these commands from the repository root.

```sh
npm ci --prefix .github/browser --ignore-scripts
(cd .github/browser && npx playwright install chromium && node check.cjs)
```

These checks cover selected paths. Use a keyboard and screen reader to review new views, chart descriptions and focus order.
