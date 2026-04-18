import pandas as pd
import numpy as np

dates = pd.date_range(start="2010-01-01", end="2023-12-31")

data = pd.DataFrame({
    "date": dates,
    "temperature": 25 + np.sin(np.arange(len(dates))/365)*10 + np.random.randn(len(dates)),
    "rainfall": np.random.gamma(2,2,len(dates)),
    "humidity": np.random.uniform(40,90,len(dates))
})

data.to_csv("data/climate_data.csv", index=False)