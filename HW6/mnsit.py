import numpy as np
from matplotlib import pyplot as plt
from pathlib import Path

PATH = Path(__file__).with_name('t10k-images-idx3-ubyte')
RNG = np.random.default_rng(3)

with open(PATH, 'rb') as f:
    arr = bytearray(f.read())
    magic_number = int.from_bytes(arr[:4], byteorder='big')
    num_examples = int.from_bytes(arr[4:8], byteorder='big')
    rows = int.from_bytes(arr[8:12], byteorder='big')
    cols = int.from_bytes(arr[12:16], byteorder='big')
    data = np.array(arr[16:], dtype=np.float64).reshape(num_examples, rows, cols)

X = data.reshape(num_examples, rows * cols)
ep, K = 3.5, 10
means = X[RNG.integers(0, X.shape[0], K)].copy()

# Squared Euclidean distance using the dot-product identity.
x_squared = np.sum(X ** 2, axis=1)
iterations = 0
while True:
    distances = x_squared[:, None] + np.sum(means ** 2, axis=1) - 2 * X @ means.T
    labels = np.argmin(distances, axis=1)
    new_means = means.copy()
    for j in range(K):
        members = X[labels == j]
        if len(members):
            new_means[j] = members.mean(axis=0)
    change = np.max(np.linalg.norm(new_means - means, axis=1))
    means = new_means
    iterations += 1
    if change < ep:
        break

print(f'n={num_examples}, p={rows*cols}, iterations={iterations}, final change={change:.6f}')
fig = plt.figure(figsize=(12, 5))
fig.suptitle('Converged MNIST centroids (K=10)')
for i, cj in enumerate(means):
    ax = fig.add_subplot(2, 5, i+1)
    ax.imshow(cj.reshape(rows, cols), cmap='gray', vmin=0, vmax=255)
    ax.set_title(f'Cluster {i+1}')
    ax.set_xticks([]); ax.set_yticks([])
plt.tight_layout()
plt.savefig(Path(__file__).with_name('mnist_centroids.png'), dpi=160)
plt.show()
