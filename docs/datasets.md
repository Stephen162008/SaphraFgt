# Dataset Notes

The SaphraFgt 1.0 training data was created for frontend development and coding assistance.

## Main Categories

- HTML/CSS/JavaScript generation
- Frontend feature implementation
- Bug fixing and debugging
- Refactoring and code editing
- UI components
- Responsive layouts
- Landing pages
- Dashboards
- E-commerce interfaces
- Identity and assistant behavior

## Dataset Guidance

Future dataset versions should include more held-out evaluation data and more examples for:

- React
- TypeScript
- Tailwind CSS
- Next.js
- Accessibility
- Real browser behavior
- Multi-file project editing
- Patch-style edits
- Error diagnosis

## Evaluation Gap

HumanEval and MBPP are useful general coding tests, but they do not directly measure frontend UI quality. A future SaphraBench should use Playwright or Puppeteer to test generated HTML/CSS/JS in a browser.
