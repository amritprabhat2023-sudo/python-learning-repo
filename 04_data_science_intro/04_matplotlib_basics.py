"""
Matplotlib Basics
-----------------
Setup: pip install matplotlib  (also listed in requirements.txt)

Matplotlib is the most common plotting library in the Python data ecosystem.
This file saves plots to PNG files in this same folder instead of calling
plt.show(), so it runs cleanly from a terminal / CI without popping up a
blocking window. Uncomment the plt.show() lines if you're running this
interactively and want to see the windows.
"""

import os

import matplotlib
matplotlib.use("Agg")  # non-interactive backend, safe for headless/script runs
import matplotlib.pyplot as plt

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))


def line_plot():
    days = [1, 2, 3, 4, 5, 6, 7]
    temperature = [22, 24, 23, 26, 28, 27, 25]

    plt.figure(figsize=(6, 4))
    plt.plot(days, temperature, marker="o", color="tab:blue", label="Temperature (C)")
    plt.title("Daily Temperature Over a Week")
    plt.xlabel("Day")
    plt.ylabel("Temperature (C)")
    plt.legend()
    plt.grid(True)

    out_path = os.path.join(OUTPUT_DIR, "sample_line_plot.png")
    plt.savefig(out_path)
    plt.close()
    print(f"Saved line plot -> {out_path}")
    # plt.show()  # uncomment to view interactively instead of saving


def bar_plot():
    cities = ["Delhi", "Mumbai", "Pune", "Bangalore"]
    avg_salary = [65000, 82000, 58000, 91000]

    plt.figure(figsize=(6, 4))
    plt.bar(cities, avg_salary, color="tab:green")
    plt.title("Average Salary by City")
    plt.xlabel("City")
    plt.ylabel("Average Salary (INR)")

    out_path = os.path.join(OUTPUT_DIR, "sample_bar_plot.png")
    plt.savefig(out_path)
    plt.close()
    print(f"Saved bar plot -> {out_path}")
    # plt.show()


def scatter_plot():
    # Fake correlation: hours studied vs exam score
    hours_studied = [1, 2, 3, 4, 5, 6, 7, 8]
    exam_score = [50, 55, 60, 63, 70, 75, 85, 90]

    plt.figure(figsize=(6, 4))
    plt.scatter(hours_studied, exam_score, color="tab:red")
    plt.title("Hours Studied vs Exam Score")
    plt.xlabel("Hours Studied")
    plt.ylabel("Exam Score")

    out_path = os.path.join(OUTPUT_DIR, "sample_scatter_plot.png")
    plt.savefig(out_path)
    plt.close()
    print(f"Saved scatter plot -> {out_path}")
    # plt.show()


if __name__ == "__main__":
    line_plot()
    bar_plot()
    scatter_plot()
    print("\nOpen the .png files in this folder (04_data_science_intro) to view the charts.")
