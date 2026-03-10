from medical_data_visualizer import draw_cat_plot, draw_heat_map


def main():
    print("Generating Categorical Plot...")
    draw_cat_plot()

    print("Generating Heatmap...")
    draw_heat_map()

    print("Plots saved as catplot.png and heatmap.png")


if __name__ == "__main__":
    main()