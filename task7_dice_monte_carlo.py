
from __future__ import annotations
import argparse, random
from collections import Counter
from typing import Dict

import matplotlib.pyplot as plt

THEORY = {2:1/36,3:2/36,4:3/36,5:4/36,6:5/36,7:6/36,8:5/36,9:4/36,10:3/36,11:2/36,12:1/36}

def simulate(n: int, seed: int = 42) -> Dict[int, float]:
    rng = random.Random(seed)
    cnt = Counter()
    for _ in range(n):
        s = rng.randint(1,6) + rng.randint(1,6)
        cnt[s] += 1
    return {k: cnt[k]/n for k in range(2,13)}

def plot_probs(emp: Dict[int,float], save: str):
    xs = list(range(2,13))
    emp_vals = [emp[x] for x in xs]
    th_vals  = [THEORY[x] for x in xs]
    plt.figure(figsize=(8,4))
    plt.bar([x-0.2 for x in xs], emp_vals, width=0.4, label="Монте-Карло")
    plt.bar([x+0.2 for x in xs], th_vals,  width=0.4, label="Теорія")
    plt.xticks(xs)
    plt.ylabel("Імовірність")
    plt.title("Ймовірності сум (2 кубики)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(save, dpi=150)
    print(f"Збережено графік: {save}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=200000)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--save", type=str, default="dice_probs.png")
    args = ap.parse_args()
    emp = simulate(args.n, args.seed)
    print("Емпіричні ймовірності:", emp)
    plot_probs(emp, args.save)
    # Порівняння
    mae = sum(abs(emp[k]-THEORY[k]) for k in THEORY)/len(THEORY)
    print(f"Середня абсолютна похибка vs теорія: {mae:.5f}")

if __name__ == "__main__":
    main()
