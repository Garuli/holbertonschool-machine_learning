#!/usr/bin/env python3
"""Module that performs the expectation maximization for a GMM"""
import numpy as np
initialize = __import__('4-initialize').initialize
expectation = __import__('6-expectation').expectation
maximization = __import__('7-maximization').maximization


def expectation_maximization(X, k, iterations=1000, tol=1e-5,
                             verbose=False):
    """
    Performs the expectation maximization for a GMM

    X: numpy.ndarray of shape (n, d) containing the data set
    k: positive integer, the number of clusters
    iterations: positive integer, maximum number of iterations
    tol: non-negative float, tolerance of the log likelihood used
         for early stopping
    verbose: boolean, whether to print the log likelihood

    Returns: pi, m, S, g, log_like, or None, None, None, None, None
             on failure
        pi: numpy.ndarray of shape (k,) with the priors
        m: numpy.ndarray of shape (k, d) with the centroid means
        S: numpy.ndarray of shape (k, d, d) with the covariances
        g: numpy.ndarray of shape (k, n) with the probabilities
        log_like: the log likelihood of the model
    """
    fail = (None, None, None, None, None)
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return fail
    if not isinstance(k, int) or k <= 0:
        return fail
    if not isinstance(iterations, int) or iterations <= 0:
        return fail
    if not isinstance(tol, (int, float)) or tol < 0:
        return fail
    if not isinstance(verbose, bool):
        return fail
    pi, m, S = initialize(X, k)
    if pi is None:
        return fail
    g, prev = expectation(X, pi, m, S)
    if g is None:
        return fail
    log_like = prev
    for i in range(iterations):
        if verbose and i % 10 == 0:
            print('Log Likelihood after {} iterations: {}'.format(
                i, round(prev, 5)))
        pi, m, S = maximization(X, g)
        if pi is None:
            return fail
        g, log_like = expectation(X, pi, m, S)
        if g is None:
            return fail
        if abs(log_like - prev) <= tol:
            break
        prev = log_like
    if verbose:
        print('Log Likelihood after {} iterations: {}'.format(
            i + 1, round(log_like, 5)))
    return pi, m, S, g, log_like
