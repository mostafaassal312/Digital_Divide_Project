# المسار: src/visualizer.py
import matplotlib.pyplot as plt
import seaborn as sns
import os

def save_plot(fig, filename, folder='reports/figures'):
    """
    Helper function to save plots to the reports directory.
    """
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, filename)
    fig.savefig(path, bbox_inches='tight')
    # Removed emoji
    print(f"[SUCCESS] Plot saved to: {path}")

def plot_grade_distribution(df):
    """Plots boxplot of grades by location."""
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='Location', y='Final_Grade', data=df, palette='Set2')
    plt.title('Grade Distribution by Location')
    plt.ylabel('Final Grade')
    return plt.gcf()

def plot_internet_impact(df):
    """Plots bar chart of internet impact."""
    plt.figure(figsize=(10, 6))
    sns.barplot(x='Internet_Type', y='Final_Grade', data=df, palette='viridis', errorbar=None)
    plt.title('Average Grade by Internet Speed')
    plt.ylim(0, 100)
    return plt.gcf()