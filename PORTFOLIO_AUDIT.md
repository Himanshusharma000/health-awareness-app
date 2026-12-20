# Portfolio audit — 20 December 2026

## New flagship projects (supersede the earlier synthetic-data shortlist)

The portfolio now features three new real-source-data projects under:
- [E-commerce BI & Revenue Analytics](ecommerce-bi/) — UCI Online Retail II; source downloader, cleaning pipeline, SQLite + PostgreSQL SQL, Power BI/Excel guide and Streamlit dashboard.
- [Customer Churn & Retention Intelligence](churn-retention-intelligence/) — IBM Telco sample; preprocessing, three model families, imbalance handling, validation threshold selection, full classification metrics, SQL, Streamlit and optional SHAP.
- [Demand Forecasting & Inventory Optimization](demand-inventory-forecasting/) — M5 retail forecasting dataset; chronological backtest, baselines, gradient-boosting forecasts, SQL and inventory planning dashboard.

**Verification status:** These new folders and source files are committed to this public repository. The pipelines have not yet been run end-to-end against the downloaded source datasets in this environment. A GitHub Actions syntax-only compile check has been added; that check does not establish runtime correctness, model quality, or successful dashboard deployment. Do not publish metrics or screenshots until a local run has completed and the outputs have been reviewed.

## Previous portfolio audit

The following section records the earlier audit of the original projects. It remains useful for assessing the older applications, but its old top-three recommendation is superseded by the new flagship selection below.

## Repository-by-repository findings

| Project | What exists | Current assessment | CV use |
|---|---|---|---|
| [Sales Analytics](sales-analytics/) | Python/Pandas/NumPy workflow; generated retail transactions; category, store and monthly KPIs; CSV/JSON exports; reproducible preview generator | Python CI passed on 20 December 2026. Preview image generated and committed on 20 December 2026. Dataset is synthetic, not company data. | **Recommended** |
| [Customer Churn Prediction](customer-churn-ml/) | Synthetic customer data; Logistic Regression, Random Forest and Gradient Boosting; accuracy, precision, recall, F1, ROC-AUC and confusion matrices; reproducible preview generator | Python CI passed on 20 December 2026. Preview image generated and committed on 20 December 2026. Model recall is low at the default threshold; keep that limitation visible. | **Recommended**, with synthetic-data disclosure |
| [Student Attendance Analyser](https://github.com/HimanshuSharma000/student-attendace-analyser-) | CSV ingestion, attendance calculations, threshold alerts, unit tests and reproducible report generator | GitHub Actions compilation and unit tests passed; attendance report image generated and committed on 20 December 2026. | **Recommended** |
| [LIBTrack](https://github.com/HimanshuSharma000/Library-management-system) | Python CLI, SQLite data layer, books/members/issue history; modular implementation and six unit tests | GitHub Actions passed on 20 December 2026, including compilation and all six unit tests. | Optional after you understand the database code |
| [Pediatric Hospital Management UI](https://github.com/HimanshuSharma000/hospital-management-system) | Large single-file HTML/CSS/JavaScript interface | Frontend prototype only. No verified backend or database is present. Do not describe it as a deployed hospital management system. | Do not prioritise for a Data Analyst CV |
| [Smart Task Manager](https://github.com/HimanshuSharma000/todo-app) | Browser task CRUD, search, filters, priorities and localStorage persistence | Frontend app by source inspection; data stays in the current browser profile and there is no account sync/backend. Manual browser testing is still needed. | Optional for a web-development CV |
| [Health Awareness App](health-awareness-app/) | React frontend, Express API, MongoDB models, Docker files and CI | GitHub Actions passed on 20 December 2026: backend dependency install + syntax test; frontend lint + production build. This does not prove MongoDB integration or Docker runtime. npm reported dependency vulnerabilities in an earlier install log; a full dependency/security audit remains necessary. Educational app only, not a medical service. | Include only with the correct scope and after database/Docker checks |
| [Cognitive Risk Classification Study](alzheimer-ml/) | PCA and classifier comparison using generated synthetic classification data | Not an Alzheimer's dataset, diagnosis model or clinical prediction system. Python CI passed on 20 December 2026. | Do not use as an Alzheimer's detection claim |

## Previous CV project selection (superseded by the new flagship projects)

For a fresher Data/BI Analyst or Data Science CV, lead with:

1. **Sales Analytics** — KPI reporting, aggregation, category/store comparison and monthly trends.
2. **Customer Churn Prediction** — an end-to-end classification workflow with multiple evaluation metrics.
3. **Student Attendance Analyser** — Python/CSV processing, threshold logic and automated tests.

LIBTrack can be an additional SQL/Python project. Keep the hospital project labelled as a frontend prototype. Do not claim the cognitive-risk study detects Alzheimer's.

## Verification details

- **Sales Analytics and Customer Churn:** Python CI passed on 20 December 2026. The preview workflow reran the analysis/training code, generated both PNG previews and committed the images and refreshed JSON results.
- **Student Attendance Analyser:** GitHub Actions passed compilation and unit tests; a separate preview workflow generated and committed the report PNG on 20 December 2026.
- **LIBTrack:** six unit tests passed: add/list, blank-field validation, issue/return, duplicate issue prevention, unknown IDs and invalid return.
- **Health Awareness App:** GitHub Actions passed backend dependency install/syntax test and frontend ESLint + Vite production build on 20 December 2026. MongoDB integration, live API behavior and Docker Compose startup have not been verified.
- **Cognitive Risk Classification:** Python CI passed on 20 December 2026; the data remains synthetic and non-clinical.
- **Hospital UI and Todo App:** no automated browser test result was verified.

## Honest presentation rules

- Label generated datasets as synthetic or demonstration data.
- Quote metrics only from a fresh run of the exact committed code and dataset.
- Never invent users, deployments, clients, revenue impact, model accuracy or performance improvements.
- Describe the hospital project as a frontend prototype and the health project as an educational awareness app.
- Be ready to explain the code, trade-offs and limitations in an interview.
