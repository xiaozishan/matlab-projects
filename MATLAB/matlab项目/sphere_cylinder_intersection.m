% 绘制球面 x^2+y^2+z^2=4 被圆柱面 (x-1)^2+y^2=1 截得的曲面

clear; clc; close all;

% 创建球面参数方程
theta = linspace(0, 2*pi, 100);  % 方位角
phi = linspace(0, pi, 50);       % 极角
[Theta, Phi] = meshgrid(theta, phi);

% 球面参数方程（半径为2）
r = 2;
X = r * sin(Phi) .* cos(Theta);
Y = r * sin(Phi) .* sin(Theta);
Z = r * cos(Phi);

% 计算圆柱面条件：(x-1)^2 + y^2 <= 1
cylinder_condition = (X - 1).^2 + Y.^2 <= 1;

% 只保留满足圆柱条件的球面部分
X_intersection = X .* cylinder_condition;
Y_intersection = Y .* cylinder_condition;
Z_intersection = Z .* cylinder_condition;

% 将不满足条件的点设为NaN，使它们不显示
X_intersection(cylinder_condition == 0) = NaN;
Y_intersection(cylinder_condition == 0) = NaN;
Z_intersection(cylinder_condition == 0) = NaN;

% 创建图形
figure('Position', [100, 100, 1200, 400]);

% 第一个子图：完整的球面和圆柱面
subplot(1, 3, 1);
surf(X, Y, Z, 'FaceAlpha', 0.3, 'EdgeColor', 'none');
hold on;

% 绘制圆柱面
u = linspace(0, 2*pi, 50);
v = linspace(-2, 2, 50);
[U, V] = meshgrid(u, v);
X_cyl = 1 + cos(U);
Y_cyl = sin(U);
Z_cyl = V;
surf(X_cyl, Y_cyl, Z_cyl, 'FaceAlpha', 0.2, 'EdgeColor', 'none');

axis equal;
grid on;
title('完整球面和圆柱面');
xlabel('x'); ylabel('y'); zlabel('z');
view(45, 30);

% 第二个子图：截得的曲面
subplot(1, 3, 2);
surf(X_intersection, Y_intersection, Z_intersection, 'FaceColor', 'r', 'EdgeColor', 'none');
axis equal;
grid on;
title('截得的曲面');
xlabel('x'); ylabel('y'); zlabel('z');
view(45, 30);

% 第三个子图：不同视角
subplot(1, 3, 3);
surf(X_intersection, Y_intersection, Z_intersection, 'FaceColor', 'b', 'EdgeColor', 'none');
axis equal;
grid on;
title('截得曲面（侧视图）');
xlabel('x'); ylabel('y'); zlabel('z');
view(0, 0);

% 调整整体布局
sgtitle('球面 x^2+y^2+z^2=4 被圆柱面 (x-1)^2+y^2=1 截得的曲面');

% 单独创建一个更详细的图形
figure('Position', [150, 150, 800, 600]);

% 使用更精细的网格
theta_fine = linspace(0, 2*pi, 200);
phi_fine = linspace(0, pi, 100);
[Theta_fine, Phi_fine] = meshgrid(theta_fine, phi_fine);

X_fine = r * sin(Phi_fine) .* cos(Theta_fine);
Y_fine = r * sin(Phi_fine) .* sin(Theta_fine);
Z_fine = r * cos(Phi_fine);

cylinder_condition_fine = (X_fine - 1).^2 + Y_fine.^2 <= 1;

X_intersection_fine = X_fine .* cylinder_condition_fine;
Y_intersection_fine = Y_fine .* cylinder_condition_fine;
Z_intersection_fine = Z_fine .* cylinder_condition_fine;

X_intersection_fine(cylinder_condition_fine == 0) = NaN;
Y_intersection_fine(cylinder_condition_fine == 0) = NaN;
Z_intersection_fine(cylinder_condition_fine == 0) = NaN;

% 绘制精细的截得曲面
surf(X_intersection_fine, Y_intersection_fine, Z_intersection_fine, ...
     'FaceColor', 'interp', 'EdgeColor', 'none', 'FaceAlpha', 0.9);

% 添加颜色条
colorbar;
caxis([-2, 2]);

% 设置图形属性
axis equal;
grid on;
title('球面被圆柱面截得的曲面（高精度）', 'FontSize', 14);
xlabel('x轴', 'FontSize', 12);
ylabel('y轴', 'FontSize', 12);
zlabel('z轴', 'FontSize', 12);
view(45, 30);

% 计算截得曲面的面积（可选）
valid_points = ~isnan(X_intersection_fine);
dx = 4*pi/200 * pi/100;  % 参数空间的面积元素
surface_area = sum(valid_points(:)) * dx * r^2;
fprintf('截得曲面的近似面积: %.4f\n', surface_area);