import numpy as np

def solve_matrix_inverse(matrix):
    """
    计算分块对角矩阵的逆矩阵。

    Args:
      matrix: 要计算逆矩阵的矩阵 (NumPy 数组)。

    Returns:
      逆矩阵 (NumPy 数组)。
    """

    n = matrix.shape[0]
    # 构造加权拉格朗日矩阵
    weights = np.ones(n)
    # 构造分块对角矩阵
    block_matrix = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            block_matrix[i, j] = weights[i]  # 权重是矩阵的元素
    
    # 计算逆矩阵
    inverse = np.linalg.inv(block_matrix)
    return inverse

# 示例用法
if __name__ == "__main__":
    # 生成一个示例矩阵 (例如，一个 3x3 矩阵)
    matrix = np.array([[1, 2, 1],
                       [2, 4, 2],
                       [1, 2, 1]])

    # 计算逆矩阵
    inverse_matrix = solve_matrix_inverse(matrix)

    # 打印结果
    print("原始矩阵:")
    print(matrix)
    print("\n逆矩阵:")
    print(inverse_matrix)
