function matlab_string_encrypt()
    % MATLAB字符串矩阵加密算法
    % 使用随机密钥进行加密和解密
    
    % 示例使用
    original_text = 'Hello World! This is a test string for encryption.';
    fprintf('原始文本: %s\n', original_text);
    
    % 加密
    [encrypted_text, key] = encrypt_string(original_text);
    fprintf('加密后文本: %s\n', encrypted_text);
    fprintf('随机密钥: %s\n', mat2str(key));
    
    % 解密
    decrypted_text = decrypt_string(encrypted_text, key);
    fprintf('解密后文本: %s\n', decrypted_text);
    
    % 验证
    if strcmp(original_text, decrypted_text)
        fprintf('加密解密成功！\n');
    else
        fprintf('加密解密失败！\n');
    end
end

function [encrypted_text, key] = encrypt_string(plain_text)
    % 字符串加密函数
    
    % 将字符串转换为ASCII矩阵
    ascii_matrix = double(plain_text);
    
    % 生成随机密钥矩阵（与ASCII矩阵相同大小）
    [rows, cols] = size(ascii_matrix);
    key = randi([1, 100], rows, cols);  % 随机密钥范围1-100
    
    % 使用异或(XOR)操作进行加密
    encrypted_ascii = bitxor(ascii_matrix, key);
    
    % 转换回字符
    encrypted_text = char(encrypted_ascii);
end

function decrypted_text = decrypt_string(encrypted_text, key)
    % 字符串解密函数
    
    % 将加密字符串转换为ASCII矩阵
    encrypted_ascii = double(encrypted_text);
    
    % 使用相同的密钥进行解密
    decrypted_ascii = bitxor(encrypted_ascii, key);
    
    % 转换回字符
    decrypted_text = char(decrypted_ascii);
end

% 运行示例
matlab_string_encrypt();