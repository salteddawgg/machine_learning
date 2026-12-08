import numpy as np
from matplotlib import pyplot as plt
from pathlib import Path
 #this one was rough to make ngl, note to self stop working on tashfeen hw at 1am
RNG = np.random.default_rng(3)
normal = RNG.multivariate_normal
t, n = 3, 2500
spread = np.identity(2)
X = normal([-t, t], spread, n)
X = np.vstack((X, normal([t, t], spread, n)))
X = np.vstack((X, normal([t, -t], spread, n)))
X = np.vstack((X, normal([-t, -t], spread, n)))

def kmeans(X, K, ep=1e-5):
    means = X[RNG.choice(len(X), K, replace=False)].copy()
    iterations = 0
    while True:
        distances = ((X[:, None, :] - means[None, :, :]) ** 2).sum(axis=2)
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
    labels = np.argmin(((X[:, None, :] - means[None, :, :]) ** 2).sum(axis=2), axis=1)
    return means, labels, iterations

if __name__ == '__main__':
    for K in (1, 2, 3, 4):
        means, labels, iterations = kmeans(X, K)
        print(f'K={K}, iterations={iterations}\n{means}')
        plt.figure(figsize=(6, 5))
        for j in range(K):
            plt.scatter(*X[labels == j].T, s=5, alpha=0.35, label=f'Cluster {j+1}')
        plt.scatter(*means.T, marker='*', c='black', s=110, label='Centroids')
        plt.title(f'K-means clustering (K={K})')
        plt.xlabel('x-axis'); plt.ylabel('y-axis')
        plt.xlim(-7.5, 7.5); plt.ylim(-7.5, 7.5)
        plt.legend(loc='upper right', fontsize=8)
        plt.tight_layout()
        plt.savefig(Path(__file__).with_name(f'clusters_K{K}.png'), dpi=160)
    plt.show()
