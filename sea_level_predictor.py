import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')
    
    # Create scatter plot
    plt.figure(figsize=(12, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], alpha=0.5)
    
    # Calculate line of best fit using all data
    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # Create line extending to 2050
    x_line = list(range(df['Year'].min(), 2051))
    y_line = [slope * x + intercept for x in x_line]
    plt.plot(x_line, y_line, 'r', label='Best Fit (All Data)')
    
    # Calculate line of best fit using data from 2000 onwards
    df_2000 = df[df['Year'] >= 2000]
    slope_2000, intercept_2000, _, _, _ = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])
    
    # Create line from 2000 to 2050
    x_line_2000 = list(range(2000, 2051))
    y_line_2000 = [slope_2000 * x + intercept_2000 for x in x_line_2000]
    plt.plot(x_line_2000, y_line_2000, 'g', label='Best Fit (2000+)')
    
    # Set labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # Save and return figure
    plt.savefig('sea_level_plot.png')
    return plt.gcf()
