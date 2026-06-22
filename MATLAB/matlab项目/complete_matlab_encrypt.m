function complete_encryption_system()
    % 完整的MATLAB字符串矩阵加密系统
    % 包含多种加密模式和随机密钥生成
    
    fprintf('=== MATLAB 字符串矩阵加密系统 ===\n\n');
    
    % 测试不同的加密模式
    test_string = 'Hello World! This is a test of the MATLAB encryption system.';
    fprintf('原始文本: %s\n\n', test_string);
    
    % 模式1: 简单XOR加密
    fprintf('--- 模式1: 简单XOR加密 ---\n');
    [enc1, key1] = simple_xor_encrypt(test_string);
    dec1 = simple_xor_decrypt(enc1, key1);
    fprintf('加密文本: %s\n', enc1);
    fprintf('解密文本: %s\n', dec1);
    fprintf('加密状态: %s\n\n', strcmp(test_string, dec1) ? '成功' : '失败');
    
    % 模式2: 矩阵变换加密
    fprintf('--- 模式2: 矩阵变换加密 ---\n');
    [enc2, key2] = matrix_transform_encrypt(test_string);
    dec2 = matrix_transform_decrypt(enc2, key2);
    fprintf('加密文本: %s\n', enc2);
    fprintf('解密文本: %s\n', dec2);
    fprintf('加密状态: %s\n\n', strcmp(test_string, dec2) ? '成功' : '失败');
    
    % 模式3: 混合加密（推荐）
    fprintf('--- 模式3: 混合加密（推荐） ---\n');
    [enc3, key3] = hybrid_encrypt(test_string);
    dec3 = hybrid_decrypt(enc3, key3);
    fprintf('加密文本: %s\n', enc3);
    fprintf('解密文本: %s\n', dec3);
    fprintf('加密状态: %s\n\n', strcmp(test_string, dec3) ? '成功' : '失败');
    
    fprintf('=== 加密系统测试完成 ===\n');
end

function [encrypted, key] = simple_xor_encrypt(plaintext)
    % 简单XOR加密
    ascii_vals = double(plaintext);
    key = randi([1, 255], size(ascii_vals));
    encrypted_ascii = bitxor(ascii_vals, key);
    encrypted = char(encrypted_ascii);
end

function decrypted = simple_xor_decrypt(encrypted, key)
    % 简单XOR解密
    encrypted_ascii = double(encrypted);
    decrypted_ascii = bitxor(encrypted_ascii, key);
    decrypted = char(decrypted_ascii);
end

function [encrypted, key] = matrix_transform_encrypt(plaintext)
    % 矩阵变换加密
    ascii_vals = double(plaintext);
    n = length(ascii_vals);
    
    % 生成随机密钥矩阵（n x n）
    key = randi([1, 100], n, n);
    
    % 使用密钥矩阵变换文本
    % 将ascii值转为列向量并乘以密钥矩阵
    ascii_col = ascii_vals';
    transformed = mod(ascii_col * key, 256);
    
    % 转换回字符
    encrypted = char(mod(transformed', 256));
end

function decrypted = matrix_transform_decrypt(encrypted, key)
    % 矩阵变换解密
    encrypted_ascii = double(encrypted);
    
    % 计算密钥矩阵的逆矩阵
    % 由于我们使用模运算，需要计算模逆矩阵
    % 为简化，这里使用伪逆
    encrypted_col = encrypted_ascii';
    
    % 尝试解密（这是一个简化的版本）
    % 在实际应用中需要更复杂的模逆运算
    try
        key_inv = inv(key);
        decrypted_ascii = mod(encrypted_col * key_inv, 256);
        decrypted = char(round(decrypted_ascii'));
    catch
        % 如果矩阵不可逆，使用伪逆
        key_pinv = pinv(key);
        decrypted_ascii = mod(encrypted_col * key_pinv, 256);
        decrypted = char(round(decrypted_ascii'));
    end
end

function [encrypted, key] = hybrid_encrypt(plaintext)
    % 混合加密方法（推荐）
    % 结合多种加密技术
    
    % 第一步：简单的字符偏移
    ascii_vals = double(plaintext);
    shift_key = randi([1, 50], 1);  % 随机偏移量
    shifted_ascii = mod(ascii_vals + shift_key, 256);
    
    % 第二步：XOR加密
    xor_key = randi([1, 255], size(shifted_ascii));
    xored_ascii = bitxor(shifted_ascii, xor_key);
    
    % 第三步：位置置换
    n = length(xored_ascii);
    perm_key = randperm(n);  % 随机置换密钥
    permuted_ascii = xored_ascii(perm_key);
    
    % 组合所有密钥
    key = {shift_key, xor_key, perm_key};
    
    encrypted = char(permuted_ascii);
end

function decrypted = hybrid_decrypt(encrypted, key)
    % 混合解密方法
    % 执行反向操作
    
    % 分解密钥
    shift_key = key{1};
    xor_key = key{2};
    perm_key = key{3};
    
    % 第一步：反向位置置换
    encrypted_ascii = double(encrypted);
    n = length(encrypted_ascii);
    unpermuted_ascii = zeros(1, n);
    for i = 1:n
        unpermuted_ascii(perm_key(i)) = encrypted_ascii(i);
    end
    
    % 第二步：反向XOR
    xored_back = bitxor(unpermuted_ascii, xor_key);
    
    % 第三步：反向字符偏移
    original_ascii = xored_back - shift_key;
    % 处理负数情况
    original_ascii(original_ascii < 0) = original_ascii(original_ascii < 0) + 256;
    original_ascii = mod(original_ascii, 256);
    
    decrypted = char(original_ascii);
end

% 运行完整的加密系统
complete_encryption_system();