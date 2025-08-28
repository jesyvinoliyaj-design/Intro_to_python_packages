from scipy import stats
import numpy as np
data = [10, 20, 30, 30, 40, 50]
print("Mean:", np.mean(data))
print("Median:", np.median(data))
# Fix: Directly access mode without indexing
mode_result = stats.mode(data, keepdims=True) # Ensure compatibility with all versions
print("Mode:", mode_result.mode.item()) # Use .item() for scalar values