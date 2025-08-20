# Email: 21f3001705@ds.study.iitm.ac.in
# Interactive Data Analysis Notebook using Marimo
# This notebook demonstrates variable relationships with reactive cells

import marimo as mo

# Cell 1: Data Generation and Setup
# This cell creates the base dataset that other cells will depend on
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Generate synthetic dataset for analysis
np.random.seed(42)
n_samples = 1000

# Create correlated variables to demonstrate relationships
temperature = np.random.normal(25, 10, n_samples)  # Temperature in Celsius
humidity = 50 + 0.3 * temperature + np.random.normal(0, 5, n_samples)  # Humidity depends on temperature
pressure = 1013 - 0.2 * temperature + np.random.normal(0, 3, n_samples)  # Pressure inversely related to temperature

# Create DataFrame
df = pd.DataFrame({
    'temperature': temperature,
    'humidity': humidity,
    'pressure': pressure
})

# Display basic statistics
mo.md(f"""
## Dataset Overview
Generated {n_samples} samples with three correlated variables:
- **Temperature**: Mean = {df['temperature'].mean():.2f}°C, Std = {df['temperature'].std():.2f}
- **Humidity**: Mean = {df['humidity'].mean():.2f}%, Std = {df['humidity'].std():.2f}
- **Pressure**: Mean = {df['pressure'].mean():.2f} hPa, Std = {df['pressure'].std():.2f}
""")

# Cell 2: Interactive Widget Setup
# This cell creates the slider widget that will control other cells
temperature_threshold = mo.ui.slider(
    start=0,
    stop=50,
    step=1,
    value=25,
    label="Temperature Threshold (°C)"
)

# Display the slider
mo.md(f"""
## Interactive Analysis Controls
Adjust the temperature threshold to see how it affects the data analysis:
{temperature_threshold}
""")

# Cell 3: Data Filtering (Depends on Cell 1 data and Cell 2 slider)
# This cell depends on both the dataset from Cell 1 and the slider value from Cell 2
filtered_df = df[df['temperature'] >= temperature_threshold.value]
high_temp_count = len(filtered_df)
total_count = len(df)
percentage = (high_temp_count / total_count) * 100

# Dynamic markdown output based on widget state
temp_status = "🔥 High" if temperature_threshold.value > 30 else "🌡️ Moderate" if temperature_threshold.value > 15 else "❄️ Low"
progress_bars = "🟩" * int(percentage // 5) + "⬜" * (20 - int(percentage // 5))

mo.md(f"""
## Filtered Data Analysis
**Temperature Threshold**: {temperature_threshold.value}°C ({temp_status})

**Data Summary**:
- Samples above threshold: {high_temp_count} / {total_count} ({percentage:.1f}%)
- Progress: {progress_bars} {percentage:.1f}%

**Key Statistics for High Temperature Data**:
- Average Humidity: {filtered_df['humidity'].mean():.2f}% ({'Higher' if filtered_df['humidity'].mean() > df['humidity'].mean() else 'Lower'} than overall average)
- Average Pressure: {filtered_df['pressure'].mean():.2f} hPa ({'Higher' if filtered_df['pressure'].mean() > df['pressure'].mean() else 'Lower'} than overall average)
""")

# Cell 4: Correlation Analysis (Depends on Cell 3 filtered data)
# This cell performs correlation analysis on the filtered dataset from Cell 3
if len(filtered_df) > 1:  # Ensure we have enough data for correlation
    correlation_matrix = filtered_df.corr()
    temp_humidity_corr = correlation_matrix.loc['temperature', 'humidity']
    temp_pressure_corr = correlation_matrix.loc['temperature', 'pressure']
    
    # Create correlation strength indicators
    def corr_strength(corr_val):
        abs_corr = abs(corr_val)
        if abs_corr > 0.7:
            return "💪 Strong"
        elif abs_corr > 0.3:
            return "👍 Moderate"
        else:
            return "👎 Weak"
    
    # Dynamic visualization of correlations
    corr_viz_temp_hum = "📈" if temp_humidity_corr > 0 else "📉"
    corr_viz_temp_press = "📈" if temp_pressure_corr > 0 else "📉"
    
    mo.md(f"""
    ## Correlation Analysis
    *Analysis based on {len(filtered_df)} samples above {temperature_threshold.value}°C threshold*
    
    **Temperature vs Humidity**: {corr_viz_temp_hum} {temp_humidity_corr:.3f} ({corr_strength(temp_humidity_corr)})
    **Temperature vs Pressure**: {corr_viz_temp_press} {temp_pressure_corr:.3f} ({corr_strength(temp_pressure_corr)})
    
    ### Interpretation:
    {"🔍 **Strong positive correlation**: As temperature increases, humidity tends to increase significantly." if temp_humidity_corr > 0.7 else
     "🔍 **Moderate correlation**: Temperature and humidity show some relationship." if abs(temp_humidity_corr) > 0.3 else
     "🔍 **Weak correlation**: Temperature and humidity show little relationship."}
    
    {"🔍 **Inverse relationship**: Higher temperatures correspond to lower pressure." if temp_pressure_corr < -0.3 else
     "🔍 **Complex relationship**: Temperature and pressure show a nuanced relationship."}
    """)
else:
    mo.md("⚠️ **Insufficient data** for correlation analysis at this threshold. Please lower the temperature threshold.")

# Cell 5: Dynamic Visualization (Depends on all previous cells)
# This cell creates a plot based on the filtered data and threshold settings
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Scatter plot 1: Temperature vs Humidity
ax1.scatter(df['temperature'], df['humidity'], alpha=0.3, color='lightblue', label='All data')
if len(filtered_df) > 0:
    ax1.scatter(filtered_df['temperature'], filtered_df['humidity'], alpha=0.7, color='red', label=f'≥{temperature_threshold.value}°C')
ax1.axvline(x=temperature_threshold.value, color='red', linestyle='--', alpha=0.7)
ax1.set_xlabel('Temperature (°C)')
ax1.set_ylabel('Humidity (%)')
ax1.set_title('Temperature vs Humidity')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Scatter plot 2: Temperature vs Pressure
ax2.scatter(df['temperature'], df['pressure'], alpha=0.3, color='lightgreen', label='All data')
if len(filtered_df) > 0:
    ax2.scatter(filtered_df['temperature'], filtered_df['pressure'], alpha=0.7, color='red', label=f'≥{temperature_threshold.value}°C')
ax2.axvline(x=temperature_threshold.value, color='red', linestyle='--', alpha=0.7)
ax2.set_xlabel('Temperature (°C)')
ax2.set_ylabel('Pressure (hPa)')
ax2.set_title('Temperature vs Pressure')
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
mo.mpl.figure(fig)
