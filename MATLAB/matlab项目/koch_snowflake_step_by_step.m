function koch_snowflake_step_by_step(n)
% KOCH_SNOWFLAKE_STEP_BY_STEP 逐步动态绘制科赫雪花曲线
% 输入参数:
%   n - 迭代次数，决定雪花的复杂程度

if nargin < 1
    n = 4; % 默认迭代次数，避免动画过长
end

% 创建图形窗口
figure('Name', '逐步动态科赫雪花曲线', 'Position', [100, 100, 800, 800]);

% 定义初始等边三角形的三个顶点
side_length = 2; % 三角形边长
x = [0, side_length/2, -side_length/2, 0];
y = [sqrt(3)*side_length/2, -sqrt(3)*side_length/6, -sqrt(3)*side_length/6, sqrt(3)*side_length/2];

% 绘制初始三角形
hold on;
plot(x, y, 'k--', 'LineWidth', 0.5); % 显示原始三角形作为参考
xlim([-1.5, 1.5]);
ylim([-0.5, 1.5]);
axis equal;
grid on;
title(['逐步绘制科赫雪花 (迭代次数: ', num2str(n), ') - 准备开始']);
drawnow;

% 逐步对每条边应用科赫雪花算法
total_edges = 3 * (4^n); % 大约的总边数
current_edge = 0;

for edge_idx = 1:3
    [new_x, new_y] = koch_line(x(edge_idx), y(edge_idx), x(edge_idx+1), y(edge_idx+1), n);
    
    % 逐步绘制线段以显示动画效果
    for point_idx = 1:length(new_x)-1
        plot(new_x(1:point_idx+1), new_y(1:point_idx+1), 'b-', 'LineWidth', 1.5);
        title(['逐步绘制科赫雪花 (迭代次数: ', num2str(n), ') - 边: ', num2str(edge_idx), '/3']);
        drawnow;
        pause(0.01); % 短暂停顿以显示绘制过程
    end
end

title(['科赫雪花绘制完成 (迭代次数: ', num2str(n), ')']);
hold off;

fprintf('科赫雪花逐步绘制完成！最终迭代次数: %d\n', n);

end

function [new_x, new_y] = koch_line(x1, y1, x2, y2, n)
% KOCH_LINE 对线段应用科赫曲线算法
% 输入: 线段起点(x1,y1)和终点(x2,y2)，迭代次数n
% 输出: 经过科赫变换后的坐标点序列

if n == 0
    % 递归终止条件：直接返回起点和终点
    new_x = [x1, x2];
    new_y = [y1, y2];
    return;
end

% 计算四个关键点（将线段分成三等分）
% 第一个点：线段的起点
p1_x = x1;
p1_y = y1;

% 第二个点：线段的三分之一处
p2_x = (2*x1 + x2) / 3;
p2_y = (2*y1 + y2) / 3;

% 第三个点：等边三角形的顶点
angle = pi/3; % 60度
cos_a = cos(angle);
sin_a = sin(angle);
p3_x = p2_x + (x2-x1)*cos_a/3 - (y2-y1)*sin_a/3;
p3_y = p2_y + (x2-x1)*sin_a/3 + (y2-y1)*cos_a/3;

% 第四个点：线段的三分之二处
p4_x = (x1 + 2*x2) / 3;
p4_y = (y1 + 2*y2) / 3;

% 第五个点：线段的终点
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