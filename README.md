# SpendWise – Personal Income & Expense Tracker
A static personal-finance application written in HTML, CSS and JavaScript. Record, edit and delete real user-entered income and expenses, filter by month, view summaries and expense charts, and export CSV reports. No backend, APIs, paid services or training data.

## Run / deploy
Open `index.html` in a modern browser, or use VS Code Live Server. For GitHub Pages, upload the contents of this folder at the repository root (not the ZIP). In Settings → Pages choose Deploy from a branch → main → / (root) → Save. Open the published URL once GitHub reports deployment success. No build step.

## Storage and privacy
LocalStorage stores JSON records by browser profile and website origin; it is not a database server or encrypted vault. Users on separate devices/profiles have separate data. People sharing a browser profile can see the same records. Clearing site data removes records. CSV export is a report, not an automatic restore feature. For demonstrations use non-sensitive data. No authentication or cross-device sync.

## Files
- `index.html`: form, summaries, transaction table and controls.
- `style.css`: responsive layout.
- `app.js`: validation, CRUD, LocalStorage, integer-paise calculations, chart bars and CSV export.
- `INTERVIEW_GUIDE.md`: key logic and questions.

## Resume description (after understanding and running the project)
Built a responsive browser-based income and expense tracker with CRUD operations, monthly financial summaries, category-wise spending charts and CSV export. Used LocalStorage for client-side persistence and integer-paise calculations to avoid floating-point currency rounding issues. Tech: HTML, CSS, JavaScript, LocalStorage.

## Testing notes
Chromium UI interactions were tested using inline-loaded project assets because direct navigation was blocked in the test environment. LocalStorage reads/writes were exercised using a storage substitute; real-origin persistence must be verified on the published site.
