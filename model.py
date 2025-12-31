import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
import os

def forecast_sales(steps):
    base_path = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_path, "sales_data.csv")

    data = pd.read_csv(csv_path)
    data['date'] = pd.to_datetime(data['date'])
    data.set_index('date', inplace=True)

    model = ARIMA(data['sales'], order=(1, 1, 1))
    model_fit = model.fit()

    forecast = model_fit.forecast(steps=steps)
    return forecast.tolist()
