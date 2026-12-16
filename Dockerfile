FROM node:22-bookworm-slim AS ui
WORKDIR /ui
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

FROM python:3.12-slim
WORKDIR /app
COPY backend/requirements.txt ./backend/
RUN pip install --no-cache-dir -r backend/requirements.txt
COPY backend/main.py backend/production.py ./backend/
COPY processed_data/daily_sales.csv processed_data/delivered_sales.csv processed_data/test_predictions.csv processed_data/final_model_comparison.csv processed_data/feature_importance.csv ./processed_data/
COPY models/best_sales_forecasting_model.pkl ./models/
COPY --from=ui /ui/dist ./frontend/dist
ENV PYTHONDONTWRITEBYTECODE=1
USER 10001
CMD ["sh","-c","exec python -m uvicorn backend.production:app --host 0.0.0.0 --port ${PORT:-8000}"]
