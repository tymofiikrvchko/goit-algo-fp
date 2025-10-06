
from __future__ import annotations
import argparse
from typing import Dict, List, Tuple

items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

def greedy_algorithm(budget: int) -> Tuple[int, List[str]]:
    """0/1 варіант: беремо не більше однієї одиниці кожної страви, у порядку кращого ratio."""
    candidates = sorted(((v["calories"]/v["cost"], name) for name,v in items.items()), reverse=True)
    total_cal, chosen = 0, []
    remaining = budget
    for ratio, name in candidates:
        c = items[name]["cost"]
        if c <= remaining:
            chosen.append(name)
            total_cal += items[name]["calories"]
            remaining -= c
    return total_cal, chosen

def dynamic_programming(budget: int) -> Tuple[int, List[str]]:
    """0/1-рюкзак: максимізує калорії за бюджетом. Повертає (макс калорії, список назв)."""
    names = list(items.keys())
    costs = [items[n]["cost"] for n in names]
    cals  = [items[n]["calories"] for n in names]
    n = len(names)
    # dp[i][b] = макс калорії з перших i предметів при бюджеті b
    dp = [[0]*(budget+1) for _ in range(n+1)]
    take = [[False]*(budget+1) for _ in range(n+1)]
    for i in range(1,n+1):
        for b in range(budget+1):
            dp[i][b] = dp[i-1][b]
            if costs[i-1] <= b:
                val = dp[i-1][b-costs[i-1]] + cals[i-1]
                if val > dp[i][b]:
                    dp[i][b] = val
                    take[i][b] = True
    # відновити вибір
    b = budget; chosen = []
    for i in range(n,0,-1):
        if take[i][b]:
            chosen.append(names[i-1])
            b -= costs[i-1]
    chosen.reverse()
    return dp[n][budget], chosen

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=100)
    args = ap.parse_args()
    g_cal, g_set = greedy_algorithm(args.budget)
    d_cal, d_set = dynamic_programming(args.budget)
    print(f"Бюджет: {args.budget}")
    print("Greedy   :", g_cal, g_set)
    print("DP (0/1) :", d_cal, d_set)

if __name__ == "__main__":
    main()
