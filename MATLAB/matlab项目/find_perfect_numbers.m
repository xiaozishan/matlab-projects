% 寻找完美数的MATLAB脚本
% 完美数：等于其所有真因子之和的正整数

clear; clc;

%% 方法1：暴力枚举法
function perfect_nums = findPerfectNumbers_bruteforce(max_num)
    perfect_nums = [];
    for n = 2:max_num
        % 找出n的所有真因子
        factors = [];
        for i = 1:n/2
            if mod(n, i) == 0
                factors = [factors, i];
            end
        end
        % 检查是否为完美数
        if sum(factors) == n
            perfect_nums = [perfect_nums, n];
            fprintf('找到完美数: %d, 因子: %s\n', n, mat2str(factors));
        end
    end
end

%% 方法2：优化的因子求和法
function perfect_nums = findPerfectNumbers_optimized(max_num)
    perfect_nums = [];
    for n = 2:max_num
        factor_sum = 1; % 1是所有大于1的数的因子
        
        % 只需要检查到sqrt(n)
        for i = 2:sqrt(n)
            if mod(n, i) == 0
                factor_sum = factor_sum + i;
                if i ~= n/i  % 避免重复添加平方数
                    factor_sum = factor_sum + n/i;
                end
            end
        end
        
        if factor_sum == n
            perfect_nums = [perfect_nums, n];
            fprintf('找到完美数: %d\n', n);
        end
    end
end

%% 方法3：利用欧拉-欧几里得定理
% 根据定理：如果 2^p - 1 是梅森素数，则 2^(p-1) * (2^p - 1) 是完美数
function perfect_nums = findPerfectNumbers_euler(max_p)
    perfect_nums = [];
    for p = 2:max_p
        % 检查 2^p - 1 是否为素数（梅森素数）
        mersenne = 2^p - 1;
        if isPrime(mersenne)
            perfect_num = 2^(p-1) * mersenne;
            perfect_nums = [perfect_nums, perfect_num];
            fprintf('p=%d, 梅森素数=%d, 完美数=%d\n', p, mersenne, perfect_num);
        end
    end
end

%% 辅助函数：检查素数
function result = isPrime(n)
    if n < 2
        result = false;
        return;
    end
    if n == 2
        result = true;
        return;
    end
    if mod(n, 2) == 0
        result = false;
        return;
    end
    
    result = true;
    for i = 3:sqrt(n)
        if mod(n, i) == 0
            result = false;
            return;
        end
    end
end

%% 主程序：演示三种方法
fprintf('=== 寻找完美数 ===\n\n');

fprintf('方法1：暴力枚举法（查找10000以内的完美数）\n');
perfect1 = findPerfectNumbers_bruteforce(10000);
fprintf('找到的完美数: %s\n\n', mat2str(perfect1));

fprintf('方法2：优化方法（查找10000以内的完美数）\n');
perfect2 = findPerfectNumbers_optimized(10000);
fprintf('找到的完美数: %s\n\n', mat2str(perfect2));

fprintf('方法3：欧拉-欧几里得定理（p<=20）\n');
perfect3 = findPerfectNumbers_euler(20);
fprintf('找到的完美数: %s\n\n', mat2str(perfect3));

%% 验证已知完美数
fprintf('=== 验证已知完美数 ===\n');
known_perfects = [6, 28, 496, 8128, 33550336];
for i = 1:length(known_perfects)
    n = known_perfects(i);
    if n <= 100000
        factors = [];
        for j = 1:n/2
            if mod(n, j) == 0
                factors = [factors, j];
            end
        end
        fprintf('%d的因子之和: %d = %d? %s\n', n, sum(factors), n, ...
                ternary(sum(factors) == n, '是完美数', '不是完美数'));
    else
        fprintf('%d (太大，跳过验证)\n', n);
    end
end

%% 性能比较
fprintf('\n=== 性能比较 ===\n');
max_num = 10000;

% 暴力法
tic;
perfect_bf = findPerfectNumbers_bruteforce(max_num);
time_bf = toc;

% 优化法
tic;
perfect_opt = findPerfectNumbers_optimized(max_num);
time_opt = toc;

fprintf('暴力法时间: %.4f秒\n', time_bf);
fprintf('优化法时间: %.4f秒\n', time_opt);
fprintf('速度提升: %.1fx\n', time_bf/time_opt);

%% 辅助函数：三元运算符
function result = ternary(condition, true_val, false_val)
    if condition
        result = true_val;
    else
        result = false_val;
    end
end