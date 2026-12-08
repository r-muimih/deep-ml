import numpy as np

def attention(Q, K, V):
    """
    Scaled dot-product attention.

    Args:
        Q: (batch_size, query_len, dim)
        K: (batch_size, key_len, dim)
        V: (batch_size, key_len, dim)

    Returns:
        output: (batch_size, query_len, dim)
    """
    batch_size, query_len, dim = Q.shape
    _, key_len, _ = K.shape

    # 1. Compatibility: how well each query matches each key
    #    (batch, query_len, dim) @ (batch, dim, key_len) -> (batch, query_len, key_len)
    scores = np.matmul(Q, K.transpose(0, 2, 1))

    # Scale by sqrt(dim) so large dims don't push softmax into saturation
    scores = scores / np.sqrt(dim)

    # 2. Softmax over the key axis (numerically stable: subtract the row max)
    scores = scores - np.max(scores, axis=-1, keepdims=True)
    exp_scores = np.exp(scores)
    weights = exp_scores / np.sum(exp_scores, axis=-1, keepdims=True)  # non-negative, rows sum to 1

    # 3. Weighted sum of values
    #    (batch, query_len, key_len) @ (batch, key_len, dim) -> (batch, query_len, dim)
    output = np.matmul(weights, V)

    return output