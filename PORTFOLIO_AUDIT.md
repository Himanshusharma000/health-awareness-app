# Portfolio audit — 20 December 2026

This is an evidence-based review of the six public repositories visible in the connected GitHub account, plus the three Python modules stored inside the portfolio repository. It distinguishes source code from tested behavior.

## Executive result

- Six public repositories were found.
- The portfolio repository contains Sales Analytics, Customer Churn Prediction, a synthetic cognitive-risk classification study, and a React/Express/MongoDB Health Awareness application.
- The GitHub profile README and project-status page have been refreshed.
- Automated checks now pass for the Student Attendance Analyser and the Health Awareness App's frontend/backend CI jobs.
- LIBTrack has been refactored into a testable SQLite module; its six unit tests passed locally in this work session. A GitHub Actions run passed on 20 December 2026, including compilation and all six unit tests.

## Repository-by-repository findings

| Project | What exists | Current assessment | CV use |
|---|---|---|---|
| [Sales Analytics](sales-analytics/) | Python/Pandas/NumPy workflow; generated retail transactions; category, store and monthly KPIs; CSV/JSON exports | Strong data-analytics demonstration. Dataset is synthetic, not company data. Python CI passed on 11 October 2026; rerun before quoting metrics. | **Recommended** |
| [Customer Churn Prediction](customer-churn-ml/) | Synthetic customer data; Logistic Regression, Random Forest and Gradient Boosting; accuracy, precision, recall, F1, ROC-AUC and confusion matrices | Useful ML workflow demonstration. Metrics are illustrative and must be regenerated before quoting. Python CI passed on 11 October 2026. | **Recommended**, with synthetic-data disclosure |
| [Student Attendance Analyser](https://github.com/Himanshusharma000/student-attendace-analyser-) | CSV ingestion, attendance calculations, threshold alerts and unit tests | GitHub Actions compile and unit-test job passed on 20 December 2026. | Optional |
| [LIBTrack](https://github.com/Himanshusharma000/Library-management-system) | Python CLI, SQLite data layer, books/members/issue history; new modular implementation and six unit tests | Six unit tests passed locally in this work session. GitHub Actions passed on 20 December 2026, including compilation and all six unit tests. | Optional after you understand the database code |
| [Pediatric Hospital Management UI](https://github.com/Himanshusharma000/hospital-management-system) | Large single-file HTML/CSS/JavaScript interface | Frontend prototype only. No verified backend or database is present. Do not describe it as a deployed hospital management system. | Do not prioritise for a Data Analyst CV |
| [Smart Task Manager](https://github.com/Himanshusharma000/todo-app) | Browser task CRUD, search, filters, priorities and localStorage persistence | Frontend app by source inspection; data stays in the current browser profile and there is no account sync/backend. Manual browser testing is still needed. | Optional for a web-development CV |
| [Health Awareness App](health-awareness-app/) | React frontend, Express API, MongoDB models, Docker files and CI | GitHub Actions passed on 20 December 2026: backend dependency install + syntax test; frontend lint + production build. This does not prove MongoDB integration or Docker runtime. npm reported dependency vulnerabilities in an earlier install log; a full dependency/security audit remains necessary. Educational app only, not a medical service. | Include only with the correct scope and after database/Docker checks |
| [Cognitive Risk Classification Study](alzheimer-ml/) | PCA and classifier comparison using generated synthetic classification data | Not an Alzheimer's dataset, diagnosis model or clinical prediction system. Keep the honest study title and synthetic-data disclosure. Python CI passed on 11 October 2026. | Do not use as an Alzheimer's detection claim |

## Recommended CV project selection

For a fresher Data/BI Analyst or Data Science CV, lead with:

1. **Sales Analytics** — KPI reporting, aggregation, category/store comparison and monthly trends.
2. **Customer Churn Prediction** — an end-to-end classification workflow with multiple evaluation metrics.
3. **Student Attendance Analyser** — Python/CSV processing, threshold logic and automated tests.

LIBTrack can be an additional SQL/Python project. Keep the hospital project labelled as a frontend prototype. Do not claim the cognitive-risk study detects Alzheimer's.

## Verification details

- **Student Attendance Analyser:** GitHub Actions passed compilation and unittest discovery on 20 December 2026.
- **LIBTrack:** six unit tests passed locally: add/list, blank-field validation, issue/return, duplicate issue prevention, unknown IDs and invalid return. The new workflow has been committed but its run was not yet visible.
- **Health Awareness App:** GitHub Actions passed backend syntax checks and frontend ESLint + Vite production build on 20 December 2026. MongoDB integration, live API behavior and Docker Compose startup have not been verified.
- **Sales Analytics, Customer Churn and Cognitive Risk:** existing Python portfolio CI runs passed on 11 October 2026. These checks are older than this audit.
- **Hospital UI and Todo App:** no automated browser test result was verified.

## Honest presentation rules

- Label generated datasets as synthetic.
- Quote metrics only from a fresh run of the exact committed code and dataset.
- Never invent users, deployments, clients, revenue impact, model accuracy or performance improvements.
- Describe the hospital project as a frontend prototype and the health project as an educational awareness app.
- Be ready to explain the code, trade-offs and limitations in an interview.