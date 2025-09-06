import pandas as pd
import numpy as np


def cronbach_alpha(df: pd.DataFrame):
    n, k = df.shape

    print(df)
    print(n, k)
    print("Mean tung item")
    item_means = {col: df[col].sum() / n for col in df.columns}
    for col, m in item_means.items():
        print(f"Mean col: {m:.4f}")

    print("Tong phuong sai tung item")
    item_vars = {}
    for col in df.columns:
        dev_sq_sum = 0
        for x in df[col]:
            dev = x - item_means[col]
            dev_sq_sum += dev**2
        item_vars[col] = dev_sq_sum / (n - 1)
        print(f"Sum of devariation: {item_vars[col]}")
    sum_item_vars = sum(item_vars.values())
    print(f"Col dev: {sum_item_vars}")

    print("Tong diem moi nguoi")
    total_scores = []
    for i in range(n):
        row_sum = 0
        for col in df.columns:
            row_sum += df.iloc[i][col]
        total_scores.append(row_sum)
        print(f"Total score: {total_scores[i]}")

    print("Mean tong diem")
    total_mean = sum(total_scores) / n
    print(f"Mean dev: {total_mean}")

    print("Tong phuong sai tung nguoi")
    sum_total_vars = 0
    for t in total_scores:
        sum_total_vars += (t - total_mean) ** 2
        print(f"Sum of devariation: {(t - total_mean) ** 2}")
    print(f"Sum total dev: {sum_total_vars}")

    dev_var = sum_total_vars / (n - 1)
    print(f"Total dev: {dev_var}")

    alpha = (k / (k - 1)) * (1 - (sum_item_vars / dev_var))
    print(f"Alpha = {alpha}")


if __name__ == "__main__":
    df = pd.read_csv("data.csv", index_col=0)
    cronbach_alpha(df)
