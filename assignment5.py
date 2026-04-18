from queue import Queue
import heapq

def upper_bound(level, profit, weight, items, capacity):
    if weight >= capacity:
        return 0
    bound = profit
    total_weight = weight
    n = len(items)
    j = level + 1

    while j < n and total_weight + items[j][0] <= capacity:
        total_weight += items[j][0]
        bound += items[j][1]
        j += 1

    if j < n:
        remaining = capacity - total_weight
        bound += (remaining / items[j][0]) * items[j][1]

    return bound


# FIFO Branch and Bound
def fifo_branch_and_bound(items, capacity):
    n = len(items)
    best_profit = 0
    best_taken = [False] * n
    nodes_explored = 0

    root = {
        "level": -1,
        "profit": 0,
        "weight": 0,
        "bound": upper_bound(-1, 0, 0, items, capacity),
        "taken": [False] * n
    }

    q = Queue()
    q.put(root)

    while not q.empty():
        node = q.get()
        nodes_explored += 1

        if node["bound"] <= best_profit:
            continue

        level = node["level"] + 1
        if level >= n:
            continue

        left_weight = node["weight"] + items[level][0]
        left_profit = node["profit"] + items[level][1]
        left_taken  = node["taken"][:]
        left_taken[level] = True

        if left_weight <= capacity and left_profit > best_profit:
            best_profit = left_profit
            best_taken  = left_taken[:]

        left_bound = upper_bound(level, left_profit, left_weight, items, capacity)
        left_node = {
            "level": level,
            "profit": left_profit,
            "weight": left_weight,
            "bound": left_bound,
            "taken": left_taken
        }
        if left_bound > best_profit:
            q.put(left_node)

        right_taken = node["taken"][:]
        right_taken[level] = False
        right_bound = upper_bound(level, node["profit"], node["weight"], items, capacity)
        right_node = {
            "level": level,
            "profit": node["profit"],
            "weight": node["weight"],
            "bound": right_bound,
            "taken": right_taken
        }
        if right_bound > best_profit:
            q.put(right_node)

    return best_profit, best_taken, nodes_explored

# Least Cost (LC) Branch and Bound
def lc_branch_and_bound(items, capacity):
    n = len(items)
    best_profit = 0
    best_taken = [False] * n
    nodes_explored = 0
    counter = 0  

    root_bound = upper_bound(-1, 0, 0, items, capacity)

    heap = [(-root_bound, counter, {
        "level": -1,
        "profit": 0,
        "weight": 0,
        "bound": root_bound,
        "taken": [False] * n
    })]

    while heap:
        neg_bound, _, node = heapq.heappop(heap)
        nodes_explored += 1

        if -neg_bound <= best_profit:
            continue

        level = node["level"] + 1
        if level >= n:
            continue

        left_weight = node["weight"] + items[level][0]
        left_profit = node["profit"] + items[level][1]
        left_taken  = node["taken"][:]
        left_taken[level] = True

        if left_weight <= capacity and left_profit > best_profit:
            best_profit = left_profit
            best_taken  = left_taken[:]

        left_bound = upper_bound(level, left_profit, left_weight, items, capacity)
        if left_bound > best_profit:
            counter += 1
            heapq.heappush(heap, (-left_bound, counter, {
                "level": level,
                "profit": left_profit,
                "weight": left_weight,
                "bound": left_bound,
                "taken": left_taken
            }))

        right_taken = node["taken"][:]
        right_taken[level] = False
        right_bound = upper_bound(level, node["profit"], node["weight"], items, capacity)
        if right_bound > best_profit:
            counter += 1
            heapq.heappush(heap, (-right_bound, counter, {
                "level": level,
                "profit": node["profit"],
                "weight": node["weight"],
                "bound": right_bound,
                "taken": right_taken
            }))

    return best_profit, best_taken, nodes_explored

# Main — User Input
print("=" * 50)
print("  Branch and Bound — 0/1 Knapsack Problem")
print("=" * 50)

n = int(input("\nEnter number of items: "))

weights = []
profits = []

print("\nEnter weight and profit for each item:")
for i in range(n):
    w = int(input(f"  Item {i+1} - Weight: "))
    p = int(input(f"  Item {i+1} - Profit: "))
    weights.append(w)
    profits.append(p)

capacity = int(input("\nEnter knapsack capacity: "))

items = sorted(zip(weights, profits), key=lambda x: x[1] / x[0], reverse=True)

print("\nItems sorted by profit/weight ratio:")
print(f"  {'Item':<8} {'Weight':<10} {'Profit':<10} {'Ratio'}")
print("  " + "-" * 38)
for i, (w, p) in enumerate(items):
    print(f"  {i+1:<8} {w:<10} {p:<10} {p/w:.2f}")

print(f"\nCapacity: {capacity}")

print("\n" + "-" * 50)
print("  Running FIFO (Queue / BFS)...")
fifo_profit, fifo_taken, fifo_nodes = fifo_branch_and_bound(items, capacity)

selected_fifo = [(i+1, items[i][0], items[i][1]) for i, t in enumerate(fifo_taken) if t]
total_w_fifo  = sum(x[1] for x in selected_fifo)

print(f"  Best Profit    : {fifo_profit}")
print(f"  Items Selected : {[x[0] for x in selected_fifo]}")
print(f"  Total Weight   : {total_w_fifo} / {capacity}")
print(f"  Nodes Explored : {fifo_nodes}")

print("\n" + "-" * 50)
print("  Running Least Cost (Best-First / Priority Queue)...")
lc_profit, lc_taken, lc_nodes = lc_branch_and_bound(items, capacity)

selected_lc = [(i+1, items[i][0], items[i][1]) for i, t in enumerate(lc_taken) if t]
total_w_lc  = sum(x[1] for x in selected_lc)

print(f"  Best Profit    : {lc_profit}")
print(f"  Items Selected : {[x[0] for x in selected_lc]}")
print(f"  Total Weight   : {total_w_lc} / {capacity}")
print(f"  Nodes Explored : {lc_nodes}")

print("\n" + "=" * 50)
print(f"  {'Approach':<28} {'Profit':>6}  {'Nodes':>6}")
print("  " + "-" * 44)
print(f"  {'FIFO (Queue / BFS)':<28} {fifo_profit:>6}  {fifo_nodes:>6}")
print(f"  {'Least Cost (Best-First)':<28} {lc_profit:>6}  {lc_nodes:>6}")
print("=" * 50)

winner = "FIFO" if fifo_nodes <= lc_nodes else "Least Cost"
print(f"\n  '{winner}' explored fewer/equal nodes for this input.")