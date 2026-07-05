import numpy as np

weights = np.array([20, 30, 35, 80, 40], dtype=float)
distances = np.array([2, 3, 5, 2, 6], dtype=float)

def scale_to_10(values):
    return (values - values.min()) / (values.max() - values.min()) * 10

scaled_weights = scale_to_10(weights)
scaled_distances = scale_to_10(distances)

print("Scaled Weights:", scaled_weights)
print("Scaled Distances:", scaled_distances)