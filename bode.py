import numpy as np
import pandas as pd

import matplotlib.pyplot as plt

# Read CSV file
filename = 'C:/Users/Peisi/OneDrive/Dokumenter/TTT4265/Design5/målinger/bodeuLastmPot.csv'  # Change to your CSV file name
data = pd.read_csv(filename)

# Extract frequency and magnitude
frequency = data['Frequency (Hz)'].values
magnitude = data['Channel 1 Magnitude (dB)'].values

# Plot Bode magnitude plot
plt.figure(figsize=(8, 5))
plt.semilogx(frequency, magnitude, label='Magnitude')
plt.xlabel('Frequency (Hz)')
plt.ylabel('Magnitude (dB)')
plt.title('Bode Plot')
plt.grid(True, which='both', ls='--')
plt.legend()

# Calculate cutoff frequency (-3 dB point from max)
max_mag = np.max(magnitude)
cutoff_level = max_mag - 3
# Find indices where magnitude crosses cutoff level
crossings = np.where(np.diff(np.sign(magnitude - cutoff_level)))[0]
cutoff_freqs = []
for idx in crossings:
    # Linear interpolation for better accuracy
    f1, f2 = frequency[idx], frequency[idx+1]
    m1, m2 = magnitude[idx], magnitude[idx+1]
    fc = f1 + (cutoff_level - m1) * (f2 - f1) / (m2 - m1)
    cutoff_freqs.append(fc)
    plt.axvline(fc, color='r', linestyle='--', alpha=0.7)
    plt.text(fc, cutoff_level, f'{fc:.2f} Hz', rotation=90, va='bottom', ha='right', color='red')

print("Cutoff frequencies (-3 dB):", cutoff_freqs)

plt.show()