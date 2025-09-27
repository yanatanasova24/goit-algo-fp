import matplotlib.pyplot as plt
import numpy as np


def draw_branch(x, y, length, angle, depth):
    if depth == 0:
        return

    # кінцева точка гілки залежно від кута
    x_end = x + length * np.cos(np.radians(angle))
    y_end = y + length * np.sin(np.radians(angle))

    # намалювати лінію
    plt.plot([x, x_end], [y, y_end], color='purple', linewidth=3)

    # довжину для наступного рівня зменшується
    new_length = length * 0.7

    # ліва гілка
    draw_branch(x_end, y_end, new_length, angle + 45, depth - 1)

    # права гілка
    draw_branch(x_end, y_end, new_length, angle - 45, depth - 1)


def main():
    # щоб не висло довго
    min_depth = 3
    max_depth = 12
    
    depth = int(input(f"Введіть рівень рекурсії ({min_depth}-{max_depth}): "))
    depth = max(min_depth, min(depth, max_depth))

    plt.figure(figsize=(8, 8))
    plt.axis('off')

    # початкові координати, довжина гілки, кут нахилу, глибина рекурсії
    draw_branch(x=0, y=0, length=100, angle=90, depth=depth)

    plt.show()

if __name__ == "__main__":
    main()
