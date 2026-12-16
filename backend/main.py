from pathlib import Path
from functools import lru_cache
import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'processed_data'
app=FastAPI(title='Ecommerce Intelligence API')
app.add_middleware(CORSMiddleware,allow_origins=['http://localhost:5173','http://127.0.0.1:5173'],allow_methods=['GET'],allow_headers=['*'])
@lru_cache(maxsize=1)
def dataset():
    daily=pd.read_csv(DATA/'daily_sales.csv').sort_values('order_date')
    sales=pd.read_csv(DATA/'delivered_sales.csv')
    cats=sales.assign(category=sales.product_category_name_english.fillna('Unknown')).groupby('category').agg(revenue=('price','sum'),items=('price','size'),average=('price','mean')).reset_index().sort_values('revenue',ascending=False)
    def rows(df): return df.round(5).to_dict('records')
    return dict(daily=rows(daily),categories=rows(cats),predictions=rows(pd.read_csv(DATA/'test_predictions.csv')),models=rows(pd.read_csv(DATA/'final_model_comparison.csv')),features=rows(pd.read_csv(DATA/'feature_importance.csv')))
@app.get('/api/dashboard')
def dashboard(): return dataset()
@app.get('/api/health')
def health(): return {'status':'ok','model_file_present':(ROOT/'models/best_sales_forecasting_model.pkl').exists(),'prediction_source':'saved historical test predictions'}
