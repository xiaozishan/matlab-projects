% 利用正交变换将二次型化为标准形
% 二次型: f(x1,x2,x3) = x1^2 + 2x2^2 + 3x3^2 + 4x1x2 - 4x2x3

clear; clc;

% 步骤1: 构造二次型的矩阵 A
% 二次型 f(x) = x^T * A * x
% 其中 A 是对称矩阵
A = [1, 2, 0;     % x1^2的系数为1，x1x2的系数为2(4/2)，x1x3的系数为0
     2, 2, -2;    % x2x1的系数为2，x2^2的系数为2，x2x3的系数为-2(-4/2)
     0, -2, 3];   % x3x1的系数为0，x3x2的系数为-2，x3^2的系数为3

fprintf('原始二次型矩阵 A:\n');
disp(A);

% 步骤2: 求矩阵 A 的特征值和特征向量
[V, D] = eig(A);

fprintf('\n特征值矩阵 D (对角矩阵):\n');
disp(D);

fprintf('\n特征向量矩阵 V (每列为一个特征向量):\n');
disp(V);

% 步骤3: 验证特征向量是否正交
% 检查 V^T * V 是否等于单位矩阵
orthogonal_check = V' * V;
fprintf('\n正交性检查 V^T * V:\n');
disp(orthogonal_check);

% 步骤4: 如果需要，对特征向量进行正交化
% 对于对称矩阵，特征向量已经正交，但可能需要标准化
% 使用 Gram-Schmidt 正交化或直接使用 MATLAB 的 orth 函数
V_orthogonal = orth(V);

fprintf('\n正交化后的特征向量矩阵:\n');
disp(V_orthogonal);

% 验证正交化后的矩阵
orthogonal_check2 = V_orthogonal' * V_orthogonal;
fprintf('\n正交化后验证 V^T * V:\n');
disp(orthogonal_check2);

% 步骤5: 构造正交变换
% 正交变换: x = Py，其中 P 是正交矩阵
P = V_orthogonal;

% 步骤6: 计算标准形
% 标准形: f(y) = λ1*y1^2 + λ2*y2^2 + λ3*y3^2
eigenvalues = diag(D);

% 按特征值大小排序
[eigenvalues_sorted, sort_indices] = sort(abs(eigenvalues), 'descend');
P_sorted = P(:, sort_indices);

fprintf('\n排序后的特征值:\n');
disp(eigenvalues_sorted');

fprintf('\n对应的正交变换矩阵 P:\n');
disp(P_sorted);

% 步骤7: 验证正交变换
% 验证 P^T * A * P = Λ (对角矩阵)
Lambda = P_sorted' * A * P_sorted;
fprintf('\n验证正交变换结果 P^T * A * P:\n');
disp(Lambda);

% 步骤8: 写出正交变换和标准形
fprintf('\n===== 解答结果 =====\n');
fprintf('原始二次型: f(x1,x2,x3) = x1^2 + 2x2^2 + 3x3^2 + 4x1x2 - 4x2x3\n\n');

fprintf('正交变换: [x1; x2; x3] = P * [y1; y2; y3]\n');
fprintf('其中正交矩阵 P =\n');
disp(P_sorted);

fprintf('\n标准形: f(y1,y2,y3) = ');
for i = 1:length(eigenvalues_sorted)
    if i == 1
        fprintf('%.4f*y%d^2', eigenvalues_sorted(i), i);
    else
        if eigenvalues_sorted(i) >= 0
            fprintf(' + %.4f*y%d^2', eigenvalues_sorted(i), i);
        else
            fprintf(' - %.4f*y%d^2', abs(eigenvalues_sorted(i)), i);
        end
    end
end
fprintf('\n');

% 步骤9: 提供具体的变换公式
fprintf('\n具体的变换公式:\n');
fprintf('x1 = %.4f*y1 + %.4f*y2 + %.4f*y3\n', P_sorted(1,1), P_sorted(1,2), P_sorted(1,3));
fprintf('x2 = %.4f*y1 + %.4f*y2 + %.4f*y3\n', P_sorted(2,1), P_sorted(2,2), P_sorted(2,3));
fprintf('x3 = %.4f*y1 + %.4f*y2 + %.4f*y3\n', P_sorted(3,1), P_sorted(3,2), P_sorted(3,3));

% 步骤10: 验证变换的正确性
% 随机选取几个点验证变换前后二次型值相等
fprintf('\n===== 验证 =====\n');
for test_point = 1:3
    % 生成随机点
    y = randn(3,1);
    
    % 通过正交变换得到 x
    x = P_sorted * y;
    
    % 计算原始二次型值
    f_original = x' * A * x;
    
    % 计算标准形值
    f_standard = 0;
    for i = 1:length(eigenvalues_sorted)
        f_standard = f_standard + eigenvalues_sorted(i) * y(i)^2;
    end
    
    fprintf('测试点 %d: 原始值 = %.6f, 标准形值 = %.6f, 误差 = %.2e\n', ...
            test_point, f_original, f_standard, abs(f_original - f_standard));
end