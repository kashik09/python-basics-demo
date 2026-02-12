# Task 3: Libraries - Using matplotlib for visualization

"""
This module demonstrates how to use the 'matplotlib' library to:
- Create various types of charts and graphs
- Customize plot appearance
- Save visualizations to files

Install: pip install matplotlib
"""

import matplotlib.pyplot as plt


def plot_line_chart():
    """Create a simple line chart showing linear relationship."""
    x = [1, 2, 3, 4, 5, 6, 7]
    y = [2, 4, 5, 4, 6, 8, 7]

    plt.figure(figsize=(8, 5))
    plt.plot(x, y, marker='o', linestyle='-', color='#3498db', linewidth=2, markersize=8)
    plt.title('Weekly Sales Trend', fontsize=14, fontweight='bold')
    plt.xlabel('Day of Week')
    plt.ylabel('Sales (units)')
    plt.xticks(x, ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('line_chart.png', dpi=100)
    print("  Saved: line_chart.png")
    plt.close()


def plot_bar_chart():
    """Create a bar chart comparing programming language popularity."""
    languages = ['Python', 'JavaScript', 'Java', 'C++', 'Go', 'Rust']
    popularity = [30, 25, 18, 12, 8, 7]
    colors = ['#3776ab', '#f7df1e', '#b07219', '#00599C', '#00ADD8', '#dea584']

    plt.figure(figsize=(10, 6))
    bars = plt.bar(languages, popularity, color=colors, edgecolor='black', linewidth=0.5)

    for bar, val in zip(bars, popularity):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                 f'{val}%', ha='center', fontsize=10)

    plt.title('Programming Language Popularity 2024', fontsize=14, fontweight='bold')
    plt.xlabel('Language')
    plt.ylabel('Market Share (%)')
    plt.ylim(0, 35)
    plt.tight_layout()
    plt.savefig('bar_chart.png', dpi=100)
    print("  Saved: bar_chart.png")
    plt.close()


def plot_pie_chart():
    """Create a pie chart showing time distribution."""
    activities = ['Coding', 'Meetings', 'Learning', 'Review', 'Other']
    hours = [5, 2, 1.5, 1, 0.5]
    colors = ['#2ecc71', '#e74c3c', '#3498db', '#9b59b6', '#95a5a6']
    explode = (0.05, 0, 0, 0, 0)

    plt.figure(figsize=(8, 8))
    plt.pie(hours, labels=activities, autopct='%1.1f%%', colors=colors,
            explode=explode, shadow=True, startangle=90)
    plt.title("Developer's Daily Time Distribution", fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('pie_chart.png', dpi=100)
    print("  Saved: pie_chart.png")
    plt.close()


def plot_scatter():
    """Create a scatter plot showing correlation."""
    import random
    random.seed(42)

    study_hours = [1, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7, 8]
    scores = [45, 55, 52, 60, 65, 70, 72, 78, 80, 85, 88, 90, 95]
    scores = [s + random.randint(-3, 3) for s in scores]

    plt.figure(figsize=(8, 6))
    plt.scatter(study_hours, scores, c='#e74c3c', s=100, alpha=0.7, edgecolors='black')
    plt.title('Study Hours vs Test Scores', fontsize=14, fontweight='bold')
    plt.xlabel('Hours Studied')
    plt.ylabel('Test Score')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('scatter_plot.png', dpi=100)
    print("  Saved: scatter_plot.png")
    plt.close()


def plot_comparison():
    """Create a multi-line plot comparing growth rates."""
    x = range(1, 11)
    linear = [i for i in x]
    quadratic = [i ** 2 for i in x]
    exponential = [2 ** i for i in x]

    plt.figure(figsize=(10, 6))
    plt.plot(x, linear, 'b-o', label='Linear: y = x', linewidth=2)
    plt.plot(x, quadratic, 'g-s', label='Quadratic: y = x²', linewidth=2)
    plt.plot(x, exponential, 'r-^', label='Exponential: y = 2^x', linewidth=2)

    plt.title('Comparison of Growth Rates', fontsize=14, fontweight='bold')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.legend(loc='upper left')
    plt.grid(True, alpha=0.3)
    plt.yscale('log')
    plt.tight_layout()
    plt.savefig('growth_comparison.png', dpi=100)
    print("  Saved: growth_comparison.png")
    plt.close()


def plot_subplots():
    """Create a figure with multiple subplots."""
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))

    # Subplot 1: Line
    axes[0, 0].plot([1, 2, 3, 4, 5], [1, 4, 2, 5, 3], 'b-o')
    axes[0, 0].set_title('Line Plot')
    axes[0, 0].grid(True, alpha=0.3)

    # Subplot 2: Bar
    axes[0, 1].bar(['A', 'B', 'C', 'D'], [3, 7, 2, 5], color=['#e74c3c', '#3498db', '#2ecc71', '#9b59b6'])
    axes[0, 1].set_title('Bar Chart')

    # Subplot 3: Scatter
    axes[1, 0].scatter([1, 2, 3, 4, 5], [2, 3, 5, 4, 6], c='#e74c3c', s=100)
    axes[1, 0].set_title('Scatter Plot')
    axes[1, 0].grid(True, alpha=0.3)

    # Subplot 4: Histogram
    import random
    random.seed(42)
    data = [random.gauss(50, 15) for _ in range(100)]
    axes[1, 1].hist(data, bins=15, color='#3498db', edgecolor='black')
    axes[1, 1].set_title('Histogram')

    plt.suptitle('Multiple Plot Types', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('subplots.png', dpi=100)
    print("  Saved: subplots.png")
    plt.close()


if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("TASK 3: Using the 'matplotlib' Library")
    print("=" * 50)
    print("\nGenerating plots...")

    print("\n1. Line Chart - Weekly Sales")
    plot_line_chart()

    print("\n2. Bar Chart - Language Popularity")
    plot_bar_chart()

    print("\n3. Pie Chart - Time Distribution")
    plot_pie_chart()

    print("\n4. Scatter Plot - Study vs Scores")
    plot_scatter()

    print("\n5. Multi-line Comparison - Growth Rates")
    plot_comparison()

    print("\n6. Subplots - Multiple Charts in One Figure")
    plot_subplots()

    print("\n" + "=" * 50)
    print("All plots saved successfully!")
    print("=" * 50)
