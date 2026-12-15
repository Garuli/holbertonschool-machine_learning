#!/usr/bin/env python3
"""Module that performs K-means on a dataset"""
import numpy as np


def kmeans(X, k, iterations=1000):
    """
    Performs K-means on a dataset

    X: numpy.ndarray of shape (n, d) containing the dataset
    k: positive integer, the number of clusters
    iterations: positive integer, maximum number of iterations

    Returns: C, clss, or None, None on failure
        C: numpy.ndarray of shape (k, d) with the centroid means
        clss: numpy.ndarray of shape (n,) with the index of the
              cluster in C that each data point belongs to
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None
    if not isinstance(k, int) or k <= 0:
        return None, None
    if not isinstance(iterations, int) or iterations <= 0:
        return None, None
    d = X.shape[1]
    low = X.min(axis=0)
    high = X.max(axis=0)
    C = np.random.uniform(low, high, size=(k, d))
    for _ in range(iterations):
        clss = np.argmin(
            np.linalg.norm(X[:, np.newaxis] - C, axis=2), axis=1)
        new_C = C.copy()
        for j in range(k):
            points = X[clss == j]
            if points.size == 0:
                new_C[j] = np.random.uniform(low, high)
            else:
                new_C[j] = points.mean(axis=0)
        if np.array_equal(new_C, C):
            break
        C = new_C
    clss = np.argmin(np.linalg.norm(X[:, np.newaxis] - C, axis=2), axis=1)
    return C, clss
