def matrixmul(a:list[list[int|float]],b:list[list[int|float]])-> list[list[int|float]]:
    
    # print('------------------------->')
    import numpy as np
    a = np.array(a)
    b = np.array(b)
    # print(a.shape[0])
    if a.shape[1] is not b.shape[0]:
        return -1
    # print(a,b)
    x,y,z = a.shape[0], a.shape[1], b.shape[1]
    # print(x,y,z)
    result = np.zeros((x,z))
    # print(result.shape)
    for i in range(x):
        for j in range(y):
            for k in range(z):
                result[i,k] = (a[i]*b[:,k]).sum()
    return result