% 雪花曲线演示脚本（不使用subplot）
% 展示不同迭代次数的科赫雪花

% 清除工作空间和图形
clear; clc; close all;

% 分别创建多个窗口展示不同迭代次数的效果
iterations = [0, 1, 2, 3, 4];

for i = 1:length(iterations)
    n = iterations(i);
    
    % 创建新的图形窗口
    figure('Name', ['科赫雪花 (迭代次数: ', num2str(n), ')'], 'Position', [100 + (i-1)*50, 100 + (i-1)*50, 600, 600]);
    
    % 定义初始等边三角形的三个顶点
    side_length = 2;
    x = [0, side_length/2, -side_length/2, 0];
    y = [sqrt(3)*side_length/2, -sqrt(3)*side_length/6, -sqrt(3)*side_length/6, sqrt(3)*side_length/2];

    % 对每条边应用科赫雪花算法
    for j = 1:3
        [new_x, new_y] = koch_line(x(j), y(j), x(j+1), y(j+1), n);
        
        if j == 1
            final_x = new_x;
            final_y = new_y;
        else
            final_x = [final_x, new_x(2:end)];
            final_y = [final_y, new_y(2:end)];
        end
    end

    % 绘制雪花
    plot(final_x, final_y, 'b-', 'LineWidth', 1.5);
    axis equal
    title(['科赫雪花 (迭代次数: ', num2str(n), ')']);
    xlabel('X');
    ylabel('Y');
    grid on;
    xlim([-1.5, 1.5]);
    ylim([-0.5, 1.5]);
end

% 实现koch_line函数的局部版本
function [new_x, new_y] = koch_line(x1, y1, x2, y2, n)
    if n == 0
        new_x = [x1, x2];
        new_y = [y1, y2];
        return;
    end

    % 计算四个关键点（将线段分成三等分）
    p1_x = x1;
    p1_y = y1;

    p2_x = (2*x1 + x2) / 3;
    p2_y = (2*y1 + y2) / 3;

    % 计算等边三角形的顶点
    % 通过旋转向量来计算
    dx = x2 - x1;
    dy = y2 - y1;
    
    % 将向量(dx, dy)旋转60度得到第三个点
    cos60 = cos(pi/3);
    sin60 = sin(pi/3);
    
    % 旋转矩阵: (x2-x1, y2-y1) -> (x_rot, y_rot)
    x_rot = dx * cos60 - dy * sin60;
    y_rot = dx * sin60 + dy * cos60;
    
    p3_x = p2_x + x_rot/3;
    p3_y = p2_y + y_rot/3;

    p4_x = (x1 + 2*x2) / 3;
    p4_y = (y1 + 2*y2) / 3;

    p5_x = x2;
    p5_y = y2;

    % 递归处理四条新的子线段
    [seg1_x, seg1_y] = koch_line(p1_x, p1_y, p2_x, p2_y, n-1);
    [seg2_x, seg2_y] = koch_line(p2_x, p2_y, p3_x, p3_y, n-1);
    [seg3_x, seg3_y] = koch_line(p3_x, p3_y, p4_x, p4_y, n-1);
    [seg4_x, seg4_y] = koch_line(p4_x, p4_y, p5_x, p5_y, n-1);

    % 合并所有线段的坐标（去除重复点）
    new_x = [seg1_x, seg2_x(2:end), seg3_x(2:end), seg4_x(2:end)];
    new_y = [seg1_y, seg2_y(2:end), seg3_y(2:end), seg4_y(2:end)];
end