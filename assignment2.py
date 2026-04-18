class WarehouseGreedy:

    def calculate_max_profit(self, profits, weights, max_capacity):
        item_count = len(profits)
        item_list = []

        for i in range(item_count):
            item_list.append([profits[i], weights[i]])

        # Sort by profit/weight ratio
        item_list.sort(key=lambda item: item[0] / item[1], reverse=True)

        remaining_capacity = max_capacity
        total_profit = 0.0

        for profit, weight in item_list:
            if weight <= remaining_capacity:
                total_profit += profit
                remaining_capacity -= weight
            else:
                fraction = remaining_capacity / weight
                total_profit += profit * fraction
                break

        return total_profit

    def display_item_table(self, profits, weights, max_capacity):
        items = []
        n = len(profits)

        for i in range(n):
            items.append({
                "profit": profits[i],
                "weight": weights[i],
                "chosen": 0
            })

        # Sort by ratio
        items.sort(key=lambda x: x["profit"] / x["weight"], reverse=True)

        capacity_left = max_capacity

        for item in items:
            if item["weight"] <= capacity_left:
                item["chosen"] = 1
                capacity_left -= item["weight"]
            else:
                item["chosen"] = 0

        print("\nItems Sorted by Profit/Weight Ratio")
        print("-----------------------------------------------------------")
        print(f"{'Profit':<10}{'Weight':<10}{'Ratio':<10}{'Selected':<10}")
        print("-----------------------------------------------------------")

        for item in items:
            ratio = item["profit"] / item["weight"]
            print(f"{item['profit']:<10}{item['weight']:<10}{ratio:<10.2f}{item['chosen']:<10}")

        print("-----------------------------------------------------------")


def main():
    greedy_solver = WarehouseGreedy()

    n = int(input("Enter number of items: "))
    profits = []
    weights = []

    for i in range(n):
        p = int(input(f"Enter profit for item {i+1}: "))
        w = int(input(f"Enter weight for item {i+1}: "))
        profits.append(p)
        weights.append(w)

    capacity_limit = int(input("Enter maximum transport capacity: "))

    greedy_solver.display_item_table(profits, weights, capacity_limit)

    max_profit = greedy_solver.calculate_max_profit(profits, weights, capacity_limit)

    print("\nMaximum Profit Achieved (Fractional Method):")
    print(max_profit)


if __name__ == "__main__":
    main()