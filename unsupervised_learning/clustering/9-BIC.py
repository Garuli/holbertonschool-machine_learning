#!/usr/bin/env python3
"""Module that finds the best number of clusters for a GMM using BIC"""
import numpy as np
expectation_maximization = __import__('8-EM').expectation_maximization


def BIC(X, kmin=1, kmax=None, iterations=1000, tol=1e-5, verbose=False):
    """
    Finds the best number of clusters for a GMM using the Bayesian
    Information Criterion

    X: numpy.ndarray of shape (n, d) containing the data set
    kmin: positive integer, minimum number of clusters (inclusive)
    kmax: positive integer, maximum number of clusters (inclusive)
    iterations: positive integer, maximum iterations for EM
    tol: non-negative float, tolerance for EM
    verbose: boolean, whether EM prints information

    Returns: best_k, best_result, log_like, bic, or None, None, None, None
             on failure
        best_k: the best value for k based on its BIC
        best_result: tuple containing pi, m, S for the best k
        log_like: numpy.ndarray of shape (kmax - kmin + 1) with the
                  log likelihood for each cluster size tested
        bic: numpy.ndarray of shape (kmax - kmin + 1) with the BIC
             value for each cluster size tested
    """
    fail = (None, None, None, None)
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return fail
    n, d = X.shape
    if kmax is None:
        kmax = n
    if not isinstance(kmin, int) or not isinstance(kmax, int):
        return fail
    if kmin <= 0 or kmax <= kmin or kmax > n:
        return fail
    if not isinstance(iterations, int) or iterations <= 0:
        return fail
    if not isinstance(tol, (int, float)) or tol < 0:
        return fail
    if not isinstance(verbose, bool):
        return fail
    log_like = []
    bic = []
    results = []
    for k in range(kmin, kmax + 1):
        pi, m, S, _, ll = expectation_maximization(
            X, k, iterations, tol, verbose)
        if pi is None:
            return fail
        p = k * d + k * d * (d + 1) / 2 + k - 1
        log_like.append(ll)
        bic.append(p * np.log(n) - 2 * ll)
        results.append((pi, m, S))
    bic = np.array(bic)
    best = np.argmin(bic)
    return kmin + best, results[best], np.array(log_like), bic
