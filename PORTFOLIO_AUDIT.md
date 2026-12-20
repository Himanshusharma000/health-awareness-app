# Portfolio audit — 20 December 2026

This document records a source-level review of the repositories visible in the connected GitHub account. It separates code that exists from functionality that has been executed and verified.

## Executive result

- Six public repositories were found in the account.
- The portfolio repository `health-awareness-app` contains three separate Python portfolio modules plus a React/Express/MongoDB web application.
- Existing code and documentation are present across all six repositories.
- A repository listing or source-code inspection is not proof that an application works end-to-end. Runtime checks that require a browser, Node.js, MongoDB, Docker or manual interaction remain unverified unless a CI run reports success.

## Repository-by-repository findings

| Repository | What is actually present | Assessment | CV use |
|---|---|---|---|
| [Sales Analytics](sales-analytics/) inside this repository | Python/Pandas/NumPy script; reproducible synthetic retail transactions; category, store and monthly KPIs; CSV and JSON exports | Strongest data-analytics demonstration. Metrics are synthetic, not company data. Re-run before quoting any figures. | **Recommended** |
| [Customer Churn Prediction](customer-churn-ml/) inside this repository | Synthetic customer dataset; Logistic Regression, Random Forest and Gradient Boosting; accuracy, precision, recall, F1, ROC-AUC and confusion matrices | Useful ML workflow demonstration. Existing result snapshot is illustrative and must be regenerated before quoting. | **Recommended**, with synthetic-data disclosure |
| [Student Attendance Analyser](https://github.com/Himanshusharma000/student-attendace-analyser-) | Python CSV ingestion, attendance calculations, threshold alerts and unit tests | Small but clear Python project. The included tests should be run in CI before claiming tested status. | Optional |
| [LIBTrack](https://github.com/Himanshusharma000/Library-management-system) | Python CLI with SQLite tables for books, members and issue/return history | Working-scope prototype by source inspection; validation, foreign-key enforcement, transaction handling and automated tests need strengthening. | Optional after improvements |
| [Pediatric Hospital Management UI](https://github.com/Himanshusharma000/hospital-management-system) | Large single-file HTML/CSS/JavaScript interface | Frontend prototype only. No verified backend or database is present. Do not describe it as a deployed hospital management system. | Do not prioritise for a Data Analyst CV |
| [Smart Task Manager](https://github.com/Himanshusharma000/todo-app) | Browser-based task CRUD, search, filters, priorities and localStorage persistence | Functional frontend project by source inspection; data remains in the current browser profile and there is no account sync/backend. | Optional for a web-development CV |
| [Health Awareness App](health-awareness-app/) | React frontend, Express API, MongoDB models, Docker files and CI definitions | Full-stack project structure exists. Build, lint, API/database integration and Docker runtime still need successful CI/runtime evidence. It is an educational demo, not a medical service. | Include only after successful build and integration checks |
| [Cognitive Risk Classification Study](alzheimer-ml/) inside this repository | PCA and classifier comparison using generated synthetic classification data | This is **not** an Alzheimer's dataset, diagnosis model or clinical prediction system. Keep the honest study title and synthetic-data disclosure. | Do not use as an Alzheimer's detection claim |

## Recommended CV project selection

For a fresher Data/BI Analyst or Data Science CV, lead with:

1. **Sales Analytics** — strongest fit for KPI reporting, aggregation and business interpretation.
2. **Customer Churn Prediction** — demonstrates an end-to-end classification workflow and model evaluation.
3. **Student Attendance Analyser** — concise Python/CSV project, if you can explain the code and tests.

LIBTrack can be an additional SQL/Python project after its validation and test coverage are improved. Do not list the cognitive-risk study as Alzheimer's detection. Do not claim the pediatric UI has a backend.

## Verification status

The review inspected repository trees, source files and READMEs. It did not establish that all applications were launched successfully on a clean machine. Treat the following as **not yet verified** until an Actions run or local test report proves otherwise:

- Python scripts execute successfully from a clean environment.
- Unit tests pass.
- React production build and lint pass.
- Express routes work against a disposable MongoDB database.
- Docker Compose starts the complete web application.
- Hospital UI and Todo App have been manually tested in current browsers.

## Honest presentation rules

- Label generated datasets as synthetic.
- Quote metrics only from a fresh run of the exact committed code and dataset.
- Never invent users, deployments, clients, revenue impact, model accuracy or performance improvements.
- Describe the hospital project as a frontend prototype and the health project as an educational awareness app.
- Be ready to explain the code, trade-offs and limitations in an interview.
