import pandas as pd
import matplotlib.pyplot as plt

# Path to your CSV file
csv_file = 'C:/Users/Peisi/OneDrive/Dokumenter/TTT4265/Design5/målinger/scopeuLastmPot.csv'  # Change this to your actual file path

# Read the CSV, skipping the first 24 rows (header is on line 25)
df = pd.read_csv(csv_file, skiprows=24, encoding='latin1')

# Extract columns
time = df['Time (s)']
ch1 = df['Channel 1 (V)']
ch2 = df['Channel 2 (V)']

# Calculate amplitudes
amplitude_ch1 = ch1.max() 
amplitude_ch2 = ch2.max() 

print(f"Amplitude of Channel 1: {amplitude_ch1:.4f} V")
print(f"Amplitude of Channel 2: {amplitude_ch2:.4f} V")

# Plot
plt.figure(figsize=(10, 6))
plt.plot(time, ch1, label='Channel 1 (V)')
plt.plot(time, ch2, label='Channel 2 (V)')
plt.xlabel('Time (s)')
plt.ylabel('Voltage (V)')
plt.title('Channel 1 and Channel 2 Signals')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()