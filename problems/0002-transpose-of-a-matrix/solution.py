def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here
    import numpy as np
    a = np.array(a)
    b=np.zeros_like(a.T)
    r,c = a.shape
    for i in range(r):
        for j in range((c)):
            b[j,i] = a[i,j]

    return b
    pass