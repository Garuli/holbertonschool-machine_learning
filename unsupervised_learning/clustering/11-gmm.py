#!/usr/bin/env python3
"""Module that calculates a GMM from a dataset using sklearn"""
import sklearn.mixture


def gmm(X, k):
    """
    Calculates a GMM from a dataset

    X: numpy.ndarray of shape (n, d) containing the dataset
    k: the number of clusters

    Returns: pi, m, S, clss, bic
        pi: numpy.ndarray of shape (k,) with the cluster priors
        m: numpy.ndarray of shape (k, d) with the centroid means
        S: numpy.ndarray of shape (k, d, d) with the covariances
        clss: numpy.ndarray of shape (n,) with the cluster index
              of each data point
        bic: the BIC value for the model
    """
    model = sklearn.mixture.GaussianMixture(n_components=k).fit(X)
    clss = model.predict(X)
    bic = model.bic(X)
    return model.weights_, model.means_, model.covariances_, clss, bic
