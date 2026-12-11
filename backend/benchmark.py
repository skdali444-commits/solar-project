
import time
import pandas as pd
import numpy as np

df = pd.read_csv("output/hourly_prediction.csv")

python_list = df["energy_kwh"].tolist()
numpy_array = df["energy_kwh"].to_numpy()
pandas_series = df["energy_kwh"]


def benchmark(name, operation, repeat=1000):

    start = time.perf_counter()

    for _ in range(repeat):
        total = operation()

    end = time.perf_counter()

    print(name)
    print("Total energy:", total)
    print("Average time:", (end - start) / repeat)
    print()


benchmark("Python List", lambda: sum(python_list))
benchmark("NumPy Array", lambda: np.sum(numpy_array))
benchmark("Pandas Series", lambda: pandas_series.sum())
