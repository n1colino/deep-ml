import numpy as np

def partitioned_inverse(M, k):
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]

    H_inv = np.linalg.inv(H)
    S = E - F @ H_inv @ G
    S_inv = np.linalg.inv(S)

    A = S_inv
    B = -S_inv @ F @ H_inv
    C = -H_inv @ G @ S_inv
    D = H_inv + H_inv @ G @ S_inv @ F @ H_inv

    return np.block([[A, B], [C, D]])

def block_slogdet(M, k):
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]

    S = E - F @ np.linalg.inv(H) @ G
    S_inv = np.linalg.inv(S)

    sign_H, log_H  = np.linalg.slogdet(H)
    sign_S, log_S  = np.linalg.slogdet(S)

    return sign_H * sign_S, log_H + log_S

def bordered_inverse(A_inv, b, c):
    b = np.array(b).reshape(-1, 1)
    s = c - b.T @ A_inv @ b
    if abs(s.item()) < 1e-12:
        raise ValueError

    B = A_inv + (A_inv @ b @ b.T @ A_inv) / s
    C = -(A_inv @ b) / s
    D = -(b.T @ A_inv) / s
    E = np.array([[1 / s.item()]])

    return np.block([[B, C], [D, E]])