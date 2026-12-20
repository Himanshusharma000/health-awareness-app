# Himanshu Sharma — Project Portfolio

A collection of learning projects across data analytics, machine learning, Python/SQL applications and full-stack web development.

## Project catalogue

| Project | Focus | Technologies | Data / maturity note |
|---|---|---|---|
| [Sales Analytics](sales-analytics/) | KPI calculations, category/store comparisons, monthly revenue export | Python, Pandas, NumPy | Synthetic retail transactions |
| [Customer Churn Prediction](customer-churn-ml/) | Classification model comparison and evaluation | Python, Pandas, NumPy, Scikit-learn | Synthetic customer-like records |
| [Cognitive Risk Classification Study](alzheimer-ml/) | PCA and classifier comparison | Python, Scikit-learn | Synthetic classification data; not a clinical dataset |
| [Health Awareness App](health-awareness-app/) | React frontend and Express/MongoDB API | React, Node.js, Express, MongoDB | Educational web application |

## Run the Python projects

Run each module from its own directory:

```bash
cd sales-analytics
python -m pip install -r requirements.txt
python analyze.py
```

```bash
cd customer-churn-ml
python -m pip install -r requirements.txt
python train.py
```

```bash
cd alzheimer-ml
python -m pip install -r requirements.txt
python train.py
```

Each script writes reproducible outputs into its local `results/` folder.

## Run the full-stack application

See [health-awareness-app/README.md](health-awareness-app/README.md) for the Docker and manual setup steps. The application requires a working Node.js environment and MongoDB configuration.

## Important limitations

- The ML and sales projects generate synthetic data. Their results are demonstrations, not real-world business or medical findings.
- The cognitive-risk classification exercise must not be described as Alzheimer's detection.
- The health application is for learning and awareness only; it is not a diagnostic or treatment service.
- Each module has a different maturity level. Read its setup and testing notes before describing it as completed.

## Portfolio documentation

See [PORTFOLIO_AUDIT.md](PORTFOLIO_AUDIT.md) for the current module inventory and the checks still required before claiming full completion.
