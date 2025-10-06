
from __future__ import annotations
import argparse, math
from typing import Tuple, Optional

import matplotlib.pyplot as plt

def draw_branch(ax, x: float, y: float, length: float, angle: float, depth: int, ratio: float=0.7):
    if depth == 0:
        return
    # Кінцева точка поточної гілки
    x2 = x + length * math.cos(angle)
    y2 = y + length * math.sin(angle)
    ax.plot([x, x2], [y, y2], linewidth=max(1.0, depth/2.0), color="#8b1e1e")

    # Дві підгілки під кутами ±45°
    new_len = length * ratio
    draw_branch(ax, x2, y2, new_len, angle + math.radians(45), depth-1, ratio)
    draw_branch(ax, x2, y2, new_len, angle - math.radians(45), depth-1, ratio)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--depth", type=int, default=9)
    ap.add_argument("--ratio", type=float, default=0.7)
    ap.add_argument("--save", type=str, default="pythagoras_tree.png")
    args = ap.parse_args()

    fig, ax = plt.subplots(figsize=(8,6))
    ax.axis("off")
    draw_branch(ax, 0.0, -1.0, 1.6, math.radians(90), args.depth, args.ratio)
    ax.set_aspect('equal')
    ax.set_title(f"Дерево Піфагора (depth={args.depth})", fontsize=12)
    plt.tight_layout()
    plt.savefig(args.save, dpi=150, bbox_inches="tight")
    print(f"Збережено: {args.save}")

if __name__ == "__main__":
    main()
