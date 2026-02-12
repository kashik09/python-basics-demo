# Task 3: Libraries - Using matplotlib for visualization

import matplotlib.pyplot as plt


def plot_simple_line():
    """Create a simple line plot."""
    x = [1, 2, 3, 4, 5]
    y = [2, 4, 6, 8, 10]

    plt.figure(figsize=(8, 6))
    plt.plot(x, y, marker='o', linestyle='-', color='blue', label='y = 2x')
    plt.title('Simple Line Plot')
    plt.xlabel('X values')
    plt.ylabel('Y values')
    plt.legend()
    plt.grid(True)
    plt.savefig('line_plot.png')
    plt.show()


def plot_bar_chart():
    """Create a bar chart."""
    categories = ['Python', 'JavaScript', 'Java', 'C++', 'Go']
    popularity = [30, 25, 20, 15, 10]

    plt.figure(figsize=(10, 6))
    colors = ['#3776ab', '#f7df1e', '#b07219', '#00599C', '#00ADD8']
    plt.bar(categories, popularity, color=colors)
    plt.title('Programming Language Popularity')
    plt.xlabel('Language')
    plt.ylabel('Popularity (%)')
    plt.savefig('bar_chart.png')
    plt.show()


def plot_multiple_lines():
    """Create a plot with multiple lines."""
    x = range(1, 11)
    y1 = [i ** 1 for i in x]
    y2 = [i ** 2 for i in x]
    y3 = [i ** 3 for i in x]

    plt.figure(figsize=(10, 6))
    plt.plot(x, y1, label='Linear (x)', marker='o')
    plt.plot(x, y2, label='Quadratic (x²)', marker='s')
    plt.plot(x, y3, label='Cubic (x³)', marker='^')

    plt.title('Comparison of Growth Rates')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('multiple_lines.png')
    plt.show()


if __name__ == "__main__":
    print("Generating plots...")
    print("1. Simple line plot")
    plot_simple_line()

    print("2. Bar chart")
    plot_bar_chart()

    print("3. Multiple lines comparison")
    plot_multiple_lines()

    print("Plots saved as PNG files!")
