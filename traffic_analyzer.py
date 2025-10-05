import numpy as np

# Simulate 100 connections, with data sent between 50 and 2000 bytes
normal_traffic = np.random.randint(50, 2000, 100)
# ADD THE ADVERSARY: a single, large 30,000 byte transfer
bytes_data = np.append(normal_traffic, 30000)

# Establish a baseline for "normal" traffic
# NOTE: The large transfer will skew the mean and standard deviation higher!
mean_bytes = np.mean(bytes_data)
std_bytes = np.std(bytes_data)

print(f"Baseline (skewed by large transfer): Mean = {mean_bytes:.2f}, Std = {std_bytes:.2f}")

# Our rule: an anomaly is a connection > (mean + 2 * standard deviations)
anomaly_threshold = mean_bytes + (2 * std_bytes)
print(f"Anomaly Threshold: > {anomaly_threshold:.2f} bytes")

# This is the magic: Use boolean indexing to filter the data.
# It returns a new array containing only the values that meet the condition.
anomalies = bytes_data[bytes_data > anomaly_threshold]

print("\n--- ALERT! ---")
print("Anomalous Transfers Found (bytes):", anomalies)