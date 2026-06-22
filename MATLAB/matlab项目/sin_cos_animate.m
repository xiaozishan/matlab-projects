% 动态显示 sin(x) 和其导数 cos(x) 的轨迹
% 创建图形窗口
figure;
hold on;
grid on;
xlabel('x');
ylabel('y');
title('sin(x) 和其导数 cos(x) 的轨迹');
xlim([0, 4*pi]);
ylim([-1.5, 1.5]);

% 定义 x 轴范围
x = linspace(0, 4*pi, 1000);

% 计算 sin(x) 和 cos(x)
y_sin = sin(x)+cos(1.5*x)+exp(x/100);
y_cos = cos(x)-1.5*sin(x)+exp(x/100)/100;

% 初始化空的线条对象
h_sin = plot(x, y_sin, 'b-', 'LineWidth', 2, 'DisplayName', 'sin(x)');
h_cos = plot(x, y_cos, 'r--', 'LineWidth', 2, 'DisplayName', 'cos(x) (导数)');
legend show;

% 动态绘制轨迹
for i = 1:length(x)
    % 更新 sin 曲线
    h_sin.XData = x(1:i);
    h_sin.YData = y_sin(1:i);
    
    % 更新 cos 曲线（导数）
    h_cos.XData = x(1:i);
    h_cos.YData = y_cos(1:i);
    
    % 暂停以产生动画效果
    pause(0.01);
    
    % 刷新图形
    drawnow;
end

hold off;