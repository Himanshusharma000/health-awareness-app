# Health Awareness App — Frontend

React single-page frontend built with Vite. It contains educational health-awareness pages and a BMI calculator. It is not a medical diagnostic or treatment tool.

## Requirements

- Node.js 22 or later
- npm

## Install and run

From this directory:

```bash
npm install
npm run dev
```

Vite prints the local development URL in the terminal.

## Quality checks

```bash
npm run lint
npm run build
```

The production build is written to `dist/`.

## Backend

The companion Express API lives in `../backend` and expects MongoDB. Configure the backend using the parent `.env.example` file, then start MongoDB and the API separately. The frontend's build and lint checks do not prove API/database integration.

## Notes

- Do not enter real patient records or sensitive personal information.
- The application is an educational portfolio project, not a clinical service.
- Use `npm install` to reconcile the dependency lockfile with the current Tailwind/PostCSS-compatible package versions before using `npm ci`.
