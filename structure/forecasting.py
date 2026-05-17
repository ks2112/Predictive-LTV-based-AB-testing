from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_squared_error
import numpy as np


class SARIMAForecaster:
    def __init__(self, order=(1, 1, 1), seasonal_order=(1, 1, 1, 12)):
        self.order = order
        self.seasonal_order = seasonal_order
        self.model = None
        self.result = None

    def train(self, series):
        self.model = SARIMAX(
            series,
            order=self.order,
            seasonal_order=self.seasonal_order,
            enforce_stationarity=False,
            enforce_invertibility=False,
        )

        self.result = self.model.fit(disp=False)

    def forecast(self, steps=30):
        forecast = self.result.forecast(steps=steps)
        return forecast

    @staticmethod
    def evaluate(actual, predicted):
        rmse = np.sqrt(mean_squared_error(actual, predicted))
        return rmse