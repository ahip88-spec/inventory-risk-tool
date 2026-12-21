import csv
from pathlib import Path


def main():
    reorder = []
    unknown = []
    data_file = Path(__file__).resolve().with_name("inventory_data.csv")

    with data_file.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            stock_value = row["stock_level"].strip()
            if stock_value.casefold() == "out of stock":
                stock = 0
            else:
                try:
                    stock = int(stock_value)
                except ValueError:
                    unknown.append((row["product_id"], row["category"]))
                    continue

            if stock < int(row["reorder_threshold"]):
                reorder.append((row["product_id"], row["category"]))

    print("Items to reorder:")
    for product_id, category in reorder:
        print(f"{product_id}, {category}")

    print("\nUnknown stock:")
    for product_id, category in unknown:
        print(f"{product_id}, {category}")


if __name__ == "__main__":
    main()
