# TallyArc | E-commerce sales prediction

A Python data science project exploring daily revenue in the [Olist Brazilian e-commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). Six notebooks cover data inspection, cleaning, exploratory analysis, feature engineering, regression training and evaluation.

## Which model performed best?

Random Forest recorded the lowest errors across the three models in the [saved evaluation](processed_data/final_model_comparison.csv). Errors are in Brazilian reais.

| Model | MAE | RMSE | R² |
| --- | ---: | ---: | ---: |
| Random Forest | 5,436.31 | 7,128.23 | 0.537 |
| Gradient Boosting | 6,311.10 | 8,120.24 | 0.399 |
| Linear Regression | 7,440.77 | 8,949.89 | 0.270 |

The React dashboard compares actual revenue with saved test predictions. Animated playback reveals historical observations. FastAPI serves the results without running fresh inference. The model file check only confirms that the artifact exists.

## Run locally

On Windows with Python and Node.js installed, run `RUN-DASHBOARD.bat` from the repository root. Open http://127.0.0.1:5173 and leave both terminals running.

For manual startup, run these commands in separate terminals from the project root.

```sh
python -m pip install -r backend/requirements.txt
python -m uvicorn backend.main:app --port 8000
```

```sh
npm --prefix frontend ci
npm --prefix frontend run dev
```

The API reads processed CSVs. To repeat the analysis, obtain the original Olist CSVs separately, place them at the project root and review notebook paths and dependencies before running notebooks 01 through 06.

## Deployment

[Deploy to Render](https://render.com/deploy?repo=https://github.com/12408286tarun/TallyArc)

The Docker build packages the Vite production bundle with FastAPI. The browser calls /api/dashboard on the same origin. Check /api/health and then load the overview to verify data access. The blueprint requests automatic deployments from main.
