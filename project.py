import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)

data = np.random.normal(50, 10, (3, 100))

mean = np.mean(data, axis=1, keepdims=True)
centered = data - mean

cov_manual = (centered @ centered.T) / (data.shape[1] - 1)
cov_builtin = np.cov(data)
corr_matrix = np.corrcoef(data)

print("Manual Covariance Matrix")
print(cov_manual)

print("\nNumPy Covariance Matrix")
print(cov_builtin)

print("\nCorrelation Matrix")
print(corr_matrix)

P = np.array([
    [0.7, 0.2, 0.1],
    [0.3, 0.4, 0.3],
    [0.2, 0.3, 0.5]
])

states = ["Sunny", "Cloudy", "Rainy"]

current_state = 0
sequence = [states[current_state]]

for i in range(50):
    current_state = np.random.choice([0, 1, 2], p=P[current_state])
    sequence.append(states[current_state])

print("\n50 Step Simulation")
print(sequence)

eigenvalues, eigenvectors = np.linalg.eig(P.T)

index = np.argmin(np.abs(eigenvalues - 1))

steady = eigenvectors[:, index].real
steady = steady / steady.sum()

print("\nSteady State Probabilities")

for s, p in zip(states, steady):
    print(s, "=", round(p, 4))

dates = pd.date_range(start="2025-01-01", periods=365)

values = np.random.normal(100, 15, 365)

df = pd.DataFrame({"Value": values}, index=dates)

df["RollingMean"] = df["Value"].rolling(7).mean()
df["ExpandingSTD"] = df["Value"].expanding().std()

df["RollingMean"] = df["RollingMean"].bfill()
df["ExpandingSTD"] = df["ExpandingSTD"].fillna(0)

print(df.head())

mean = df["Value"].mean()
std = df["Value"].std()

colors = []

for value in df["Value"]:
    if abs(value - mean) > 2 * std:
        colors.append("red")
    else:
        colors.append("blue")

plt.figure(figsize=(15, 6))

plt.subplot(1, 2, 1)
plt.scatter(df.index, df["Value"], c=colors)
plt.title("Scatter Plot")
plt.xlabel("Date")
plt.ylabel("Value")
plt.xticks(rotation=45)

plt.subplot(1, 2, 2)
plt.plot(df.index, df["Value"], label="Raw Data")
plt.plot(df.index, df["RollingMean"], color="green", linewidth=2, label="7-Day Rolling Mean")

plt.fill_between(
    df.index,
    df["RollingMean"] - df["ExpandingSTD"],
    df["RollingMean"] + df["ExpandingSTD"],
    color="gray",
    alpha=0.3,
    label="Standard Deviation"
)

plt.title("Rolling Mean with Standard Deviation")
plt.xlabel("Date")
plt.ylabel("Value")
plt.legend()
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)

data = np.random.normal(50, 10, (3, 100))

mean = np.mean(data, axis=1, keepdims=True)
centered = data - mean

cov_manual = (centered @ centered.T) / (data.shape[1] - 1)
cov_builtin = np.cov(data)
corr_matrix = np.corrcoef(data)

print("Manual Covariance Matrix")
print(cov_manual)

print("\nNumPy Covariance Matrix")
print(cov_builtin)

print("\nCorrelation Matrix")
print(corr_matrix)

P = np.array([
    [0.7, 0.2, 0.1],
    [0.3, 0.4, 0.3],
    [0.2, 0.3, 0.5]
])

states = ["Sunny", "Cloudy", "Rainy"]

current_state = 0
sequence = [states[current_state]]

for i in range(50):
    current_state = np.random.choice([0, 1, 2], p=P[current_state])
    sequence.append(states[current_state])

print("\n50 Step Simulation")
print(sequence)

eigenvalues, eigenvectors = np.linalg.eig(P.T)

index = np.argmin(np.abs(eigenvalues - 1))

steady = eigenvectors[:, index].real
steady = steady / steady.sum()

print("\nSteady State Probabilities")

for s, p in zip(states, steady):
    print(s, "=", round(p, 4))

dates = pd.date_range(start="2025-01-01", periods=365)

values = np.random.normal(100, 15, 365)

df = pd.DataFrame({"Value": values}, index=dates)

df["RollingMean"] = df["Value"].rolling(7).mean()
df["ExpandingSTD"] = df["Value"].expanding().std()

df["RollingMean"] = df["RollingMean"].bfill()
df["ExpandingSTD"] = df["ExpandingSTD"].fillna(0)

print(df.head())

mean = df["Value"].mean()
std = df["Value"].std()

colors = []

for value in df["Value"]:
    if abs(value - mean) > 2 * std:
        colors.append("red")
    else:
        colors.append("blue")

plt.figure(figsize=(15, 6))

plt.subplot(1, 2, 1)
plt.scatter(df.index, df["Value"], c=colors)
plt.title("Scatter Plot")
plt.xlabel("Date")
plt.ylabel("Value")
plt.xticks(rotation=45)

plt.subplot(1, 2, 2)
plt.plot(df.index, df["Value"], label="Raw Data")
plt.plot(df.index, df["RollingMean"], color="green", linewidth=2, label="7-Day Rolling Mean")

plt.fill_between(
    df.index,
    df["RollingMean"] - df["ExpandingSTD"],
    df["RollingMean"] + df["ExpandingSTD"],
    color="gray",
    alpha=0.3,
    label="Standard Deviation"
)

plt.title("Rolling Mean with Standard Deviation")
plt.xlabel("Date")
plt.ylabel("Value")
plt.legend()
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()