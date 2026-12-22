import numpy as np
import matplotlib.pyplot as plt


def plot_polygon(points, output_path=None):
    plt.figure()
    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]
        if x1 == x2:
            ys = np.linspace(min(y1, y2), max(y1, y2), 200)
            xs = np.full_like(ys, x1, dtype=float)
        else:
            slope = (y2 - y1) / (x2 - x1)
            intercept = y1 - slope * x1
            xs = np.linspace(min(x1, x2), max(x1, x2), 200)
            ys = slope * xs + intercept
        plt.plot(xs, ys)

    plt.axis("equal")
    plt.grid(True)
    if output_path:
        plt.savefig(output_path, dpi=150, bbox_inches="tight")
        plt.close()
    else:
        plt.show()


def main():
    count = int(input("Number of points? ").strip())
    points = []
    for i in range(1, count + 1):
        raw = input(f"Point {i}: ").strip()
        x_str, y_str = raw.split(",")
        points.append((float(x_str.strip()), float(y_str.strip())))

    plot_polygon(points)


if __name__ == "__main__":
    main()
