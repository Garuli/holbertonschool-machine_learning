#!/usr/bin/env python3
"""Module that calculates the expectation step in the EM algorithm"""
import numpy as np
pdf = __import__('5-pdf').pdf


def expectation(X, pi, m, S):
    """
    Calculates the expectation step in the EM algorithm for a GMM

    X: numpy.ndarray of shape (n, d) containing the data set
    pi: numpy.ndarray of shape (k,) containing the priors
    m: numpy.ndarray of shape (k, d) containing the centroid means
    S: numpy.ndarray of shape (k, d, d) containing the covariances

    Returns: g, l, or None, None on failure
        g: numpy.ndarray of shape (k, n) with the posterior probabilities
        l: the total log likelihood
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None
    if not isinstance(pi, np.ndarray) or pi.ndim != 1:
        return None, None
    if not isinstance(m, np.ndarray) or m.ndim != 2:
        return None, None
    if not isinstance(S, np.ndarray) or S.ndim != 3:
        return None, None
    n, d = X.shape
    k = pi.shape[0]
    if m.shape != (k, d) or S.shape != (k, d, d):
        return None, None
    if not np.isclose(np.sum(pi), 1):
        return None, None
    g = np.zeros((k, n))
    for i in range(k):
        g[i] = pi[i] * pdf(X, m[i], S[i])
    total = np.sum(g, axis=0)
    g = g / total
    log_like = np.sum(np.log(total))
    return g, log_like
