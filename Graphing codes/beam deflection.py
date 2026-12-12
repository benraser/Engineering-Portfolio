import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

mass_mean = np.array([499.8333, 699.7333, 799.6667, 849.6667, 1049.5667]) #grams

# part 1
deflections1 = np.array([
    [0.0260, 0.0360, 0.0410, 0.0440, 0.0540], # inches
    [0.0265, 0.0365, 0.0410, 0.0440, 0.0540],
    [0.0265, 0.0360, 0.0415, 0.0440, 0.0540],
    [0.0260, 0.0365, 0.0415, 0.0440, 0.0540],
    [0.0265, 0.0365, 0.0415, 0.0440, 0.0540],
    [0.0265, 0.0365, 0.0415, 0.0440, 0.0540]
])

# Mean and Standard Deviation
mean_deflections = np.mean(deflections1, axis=0)
std_deflections = np.std(deflections1, axis=0, ddof=1)

mean_list = np.mean(deflections1, axis=0).tolist()
std_list = np.std(deflections1, axis=0, ddof=1).tolist()

print("Mean Deflections (in):", mean_deflections)
print("Std Devs (in): ", std_deflections)

loads = mass_mean * 9.81 / 1000

# data frame summary
df_summary = pd.DataFrame({
    'Load P (N)' : loads,
    'Mean Deflection (in)': mean_list,
    'Std Dev (in)': std_list
})

print(df_summary.to_string(index=False))


# Plot deflection vs load
plt.figure(figsize=(8, 5))

# Plot load vs deflection with styled error bars
plt.errorbar(
    df_summary['Load P (N)'], 
    df_summary['Mean Deflection (in)'], 
    yerr=df_summary['Std Dev (in)'], 
    fmt='o-',
    color='#1f77b4',
    ecolor='crimson',
    elinewidth=1.5,    
    capsize=5,      
    capthick=1.5,
    label=r'Experimental Mean $\pm 1$ SD'
)

plt.xlabel('Load $P$ (N)')
plt.ylabel('Deflection $\delta$ (in)')
plt.title('Beam Deflection vs. Applied Load')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(loc='upper left')

plt.tight_layout()
plt.show()