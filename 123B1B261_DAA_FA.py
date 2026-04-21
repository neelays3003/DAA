def prod_plan(d, p, h, n):
    D = sum(d)
    INF = float('inf')

    dp = [[INF] * (D + 1) for _ in range(n + 1)]
    choice = [[None] * (D + 1) for _ in range(n + 1)]
    dp[0][0] = 0

    for t in range(1, n + 1):
        for I in range(D + 1):
            for x in range(I + d[t - 1] + 1):
                prev = I + d[t - 1] - x
                if prev > D:
                    continue
                if dp[t - 1][prev] == INF:
                    continue
                cost = p[t - 1] * x + h[t - 1] * I
                candidate = dp[t - 1][prev] + cost
                if candidate < dp[t][I]:
                    dp[t][I] = candidate
                    choice[t][I] = (prev, x)

    best_I = min(range(D + 1), key=lambda i: dp[n][i])
    min_cost = dp[n][best_I]

    produce = [0] * n
    I = best_I
    for t in range(n, 0, -1):
        prev_I, x = choice[t][I]
        produce[t - 1] = x
        I = prev_I

    return min_cost, produce


def get_positive_int(prompt):
    while True:
        try:
            val = int(input(prompt))
            if val > 0:
                return val
            print("  Please enter a positive integer.")
        except ValueError:
            print("  Invalid input. Please enter an integer.")


def get_non_negative_floats(prompt, n):
    while True:
        try:
            raw = input(prompt).strip()
            vals = [float(x) for x in raw.replace(',', ' ').split()]
            if len(vals) != n:
                print(f"  Expected {n} values, got {len(vals)}. Try again.")
                continue
            if any(v < 0 for v in vals):
                print("  Values cannot be negative. Try again.")
                continue
            return vals
        except ValueError:
            print("  Invalid input. Enter space-separated numbers.")


def main():
    print("=" * 55)
    print("        Production Planning Cost Minimizer")
    print("=" * 55)

    n = get_positive_int("\nNumber of periods: ")

    print(f"\nEnter {n} space-separated values for each parameter.")
    d = get_non_negative_floats(f"Demand          (d1..d{n}): ", n)
    p = get_non_negative_floats(f"Production cost (p1..p{n}): ", n)
    h = get_non_negative_floats(f"Holding cost    (h1..h{n}): ", n)

    d = [int(x) for x in d]

    min_cost, produce = prod_plan(d, p, h, n)

    inventory = []
    inv = 0
    for t in range(n):
        inv = inv + produce[t] - d[t]
        inventory.append(inv)

    print("\n" + "-" * 55)
    print(f"{'Period':<8} {'Demand':>7} {'Produce':>8} {'Prod Cost':>10} {'Hold Cost':>10} {'Inv End':>8}")
    print("-" * 55)
    for t in range(n):
        prod_cost = p[t] * produce[t]
        hold_cost = h[t] * inventory[t]
        print(f"{t+1:<8} {d[t]:>7} {produce[t]:>8} {prod_cost:>10.2f} {hold_cost:>10.2f} {inventory[t]:>8}")
    print("-" * 55)
    print(f"{'Total demand:':<20} {sum(d):>7}")

    print("\n" + "=" * 55)
    print(f"  Minimum total cost: {min_cost:,.2f}")
    print("=" * 55)


if __name__ == "__main__":
    main()