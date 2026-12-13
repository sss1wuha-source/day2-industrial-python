from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).parent
sales = pd.read_csv(DATA_DIR / "sales.csv", parse_dates=["date"])
sales["revenue"] = np.round(
    sales["units"].to_numpy() * sales["unit_price"].to_numpy(), 2
)

print("1. Все продажи товара Book:")
print(sales.loc[sales["product"] == "Book", ["order_id", "region", "units", "revenue"]])

print("\n2. Выручка по товарам:")
by_product = (
    sales.groupby("product", as_index=False)["revenue"]
    .sum()
    .sort_values("revenue", ascending=False)
)
print(by_product)
print("Самый доходный товар:", by_product.iloc[0]["product"])

print("\n3. Сводная таблица без fill_value:")
pivot_nan = pd.pivot_table(
    sales, index="region", columns="product", values="revenue", aggfunc="sum"
)
print(pivot_nan)
