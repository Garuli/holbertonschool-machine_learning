#!/usr/bin/env python3
"""Module that calculates the PDF of a Gaussian distribution"""
import numpy as np


def pdf(X, m, S):
    """
    Calculates the probability density function of a Gaussian distribution

    X: numpy.ndarray of shape (n, d) containing the data points
    m: numpy.ndarray of shape (d,) containing the mean
    S: numpy.ndarray of shape (d, d) containing the covariance

    Returns: P, a numpy.ndarray of shape (n,) with the PDF values
             of each data point (minimum 1e-300), or None on failure
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    if not isinstance(m, np.ndarray) or m.ndim != 1:
        return None
    if not isinstance(S, np.ndarray) or S.ndim != 2:
        return None
    d = X.shape[1]
    if m.shape[0] != d or S.shape != (d, d):
        return None
    diff = X - m
    inv = np.linalg.inv(S)
    exponent = -0.5 * np.sum(diff @ inv * diff, axis=1)
    norm = np.sqrt(((2 * np.pi) ** d) * np.linalg.det(S))
    P = np.exp(exponent) / norm
    return np.maximum(P, 1e-300)
