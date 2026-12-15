#!/usr/bin/env python3
"""Module that initializes cluster centroids for K-means"""
import numpy as np


def initialize(X, k):
    """
    Initializes cluster centroids for K-means

    X: numpy.ndarray of shape (n, d) containing the dataset
    k: positive integer, the number of clusters

    Returns: numpy.ndarray of shape (k, d) with the initialized
             centroids, or None on failure
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    if not isinstance(k, int) or k <= 0:
        return None
    d = X.shape[1]
    return np.random.uniform(X.min(axis=0), X.max(axis=0), size=(k, d))
