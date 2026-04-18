def floyd_warshall(dist):
    v = len(dist)
    INF = 100000000

    for k in range(v):
        for i in range(v):
            for j in range(v):
                if dist[i][k] != INF and dist[k][j] != INF:
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])


def main():
    INF = 100000000

    n = int(input("Enter No Of Vertices : "))

    dist = []

    print()
    print(f"If No Edge Between Two Vertices then write {INF} in that")
    print()

    for i in range(n):
        row = []
        for j in range(n):
            val = int(input(f"Enter Tunnel cost from {i+1} to {j+1} vertices : "))
            row.append(val)
        dist.append(row)

    floyd_warshall(dist)

    print("\nShortest Distance Matrix:\n")

    print("     ", end="")
    for j in range(n):
        print(f"{j+1:>6}", end="")
    print()

    print("     " + "-" * (6 * n))

    for i in range(n):
        print(f"{i+1:>3} |", end="")  
        for j in range(n):
            if dist[i][j] == INF:
                print(f"{'INF':>6}", end="")
            else:
                print(f"{dist[i][j]:>6}", end="")
        print()


if __name__ == "__main__":
    main()