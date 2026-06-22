function advanced_matlab_encrypt()
    % 高级MATLAB字符串矩阵加密算法
    % 使用随机密钥和更复杂的加密方法
    
    % 示例使用
    original_text = 'Hello World! This is a test string for advanced encryption.';
    fprintf('原始文本: %s\n', original_text);
    
    % 加密
    [encrypted_text, key] = advanced_encrypt_string(original_text);
    fprintf('加密后文本: %s\n', encrypted_text);
    fprintf('随机密钥矩阵大小: [%d, %d]\n', size(key, 1), size(key, 2));
    
    % 解密
    decrypted_text = advanced_decrypt_string(encrypted_text, key);
    fprintf('解密后文本: %s\n', decrypted_text);
    
    % 验证
    if strcmp(original_text, decrypted_text)
        fprintf('高级加密解密成功！\n');
    else
        fprintf('高级加密解密失败！\n');
    end
end

function [encrypted_text, key] = advanced_encrypt_string(plain_text)
    % 高级字符串加密函数
    % 使用随机密钥进行多层加密
    
    % 将字符串转换为ASCII矩阵
    ascii_matrix = double(plain_text);
    
    % 生成随机密钥矩阵
    [rows, cols] = size(ascii_matrix);
    if cols == 1  % 如果是单列（单字符串）
        key = randi([1, 255], 1, length(plain_text));
        % 使用密钥对ASCII值进行变换
        encrypted_ascii = mod(ascii_matrix + key, 256);
        
        % 第二层加密：位置变换
        for i = 1:length(encrypted_ascii)
            encrypted_ascii(i) = bitxor(encrypted_ascii(i), key(i));
        end
    else
        key = randi([1, 255], rows, cols);
        % 使用密钥对ASCII值进行变换
        encrypted_ascii = mod(ascii_matrix + key, 256);
        
        % 第二层加密：位置变换
        for i = 1:numel(encrypted_ascii)
            encrypted_ascii(i) = bitxor(encrypted_ascii(i), key(i));
        end
    end
    
    % 转换为可打印字符
    encrypted_text = char(encrypted_ascii);
end

function decrypted_text = advanced_decrypt_string(encrypted_text, key)
    % 高级字符串解密函数
    % 执行反向操作来恢复原始文本
    
    % 将加密字符串转换为ASCII矩阵
    encrypted_ascii = double(encrypted_text);
    
    % 反向第二层加密：位置变换
    decrypted_ascii = encrypted_ascii;
    for i = 1:numel(decrypted_ascii)
        if i <= numel(key)
            decrypted_ascii(i) = bitxor(decrypted_ascii(i), key(i));
        end
    end
    
    % 反向第一层加密：减去密钥
    for i = 1:numel(decrypted_ascii)
        if i <= numel(key)
            decrypted_ascii(i) = mod(decrypted_ascii(i) - key(i), 256);
            % 处理负数情况
            if decrypted_ascii(i) < 0
                decrypted_ascii(i) = decrypted_ascii(i) + 256;
            end
        end
    end
    
    % 转换回字符
    decrypted_text = char(decrypted_ascii);
end

% 运行示例
advanced_matlab_encrypt();