
import numpy as np

def predict_future(data, n_days):
    last_value = data[-1]
    forecast = [last_value * (1 + 0.002 * i) for i in range(1, n_days + 1)]
    return np.array(forecast)
