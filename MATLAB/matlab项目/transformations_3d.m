% 三维空间几何变换演示
% 包含平移、旋转、伸缩、投影、对称等变换

clear; clc; close all;

%% 1. 定义基本变换矩阵
fprintf('===== 基本变换矩阵定义 =====\n');

% 平移变换矩阵 (4x4 齐次坐标)
tx = 2; ty = 1; tz = 3;  % 平移量
T = [1 0 0 tx; 
     0 1 0 ty; 
     0 0 1 tz; 
     0 0 0 1];
fprintf('平移变换矩阵 (平移量: [%.1f, %.1f, %.1f]):\n', tx, ty, tz);
disp(T);

% 绕X轴旋转变换矩阵
theta_x = pi/4;  % 旋转角度 45度
Rx = [1 0 0 0;
      0 cos(theta_x) -sin(theta_x) 0;
      0 sin(theta_x) cos(theta_x) 0;
      0 0 0 1];
fprintf('\n绕X轴旋转变换矩阵 (角度: %.1f度):\n', rad2deg(theta_x));
disp(Rx);

% 绕Y轴旋转变换矩阵
theta_y = pi/6;  % 旋转角度 30度
Ry = [cos(theta_y) 0 sin(theta_y) 0;
      0 1 0 0;
      -sin(theta_y) 0 cos(theta_y) 0;
      0 0 0 1];
fprintf('\n绕Y轴旋转变换矩阵 (角度: %.1f度):\n', rad2deg(theta_y));
disp(Ry);

% 绕Z轴旋转变换矩阵
theta_z = pi/3;  % 旋转角度 60度
Rz = [cos(theta_z) -sin(theta_z) 0 0;
      sin(theta_z) cos(theta_z) 0 0;
      0 0 1 0;
      0 0 0 1];
fprintf('\n绕Z轴旋转变换矩阵 (角度: %.1f度):\n', rad2deg(theta_z));
disp(Rz);

% 伸缩变换矩阵
sx = 2; sy = 0.5; sz = 1.5;  % 伸缩因子
S = [sx 0 0 0;
     0 sy 0 0;
     0 0 sz 0;
     0 0 0 1];
fprintf('\n伸缩变换矩阵 (伸缩因子: [%.1f, %.1f, %.1f]):\n', sx, sy, sz);
disp(S);

% 投影变换矩阵 (投影到XY平面)
P_xy = [1 0 0 0;
        0 1 0 0;
        0 0 0 0;
        0 0 0 1];
fprintf('\n投影变换矩阵 (投影到XY平面):\n');
disp(P_xy);

% 对称变换矩阵 (关于原点对称)
M_origin = [-1 0 0 0;
            0 -1 0 0;
            0 0 -1 0;
            0 0 0 1];
fprintf('\n对称变换矩阵 (关于原点对称):\n');
disp(M_origin);

% 关于XY平面对称
M_xy = [1 0 0 0;
        0 1 0 0;
        0 0 -1 0;
        0 0 0 1];
fprintf('\n对称变换矩阵 (关于XY平面对称):\n');
disp(M_xy);

%% 2. 创建测试曲面和曲线
fprintf('\n===== 创建测试图形 =====\n');

% 创建参数化曲面：球面
u = linspace(0, 2*pi, 30);
v = linspace(0, pi, 20);
[U, V] = meshgrid(u, v);

% 球面参数方程
R = 2;  % 球半径
X_orig = R * sin(V) .* cos(U);
Y_orig = R * sin(V) .* sin(U);
Z_orig = R * cos(V);

% 创建测试曲线：螺旋线
t = linspace(0, 4*pi, 100);
x_curve = cos(t);
y_curve = sin(t);
z_curve = t / (2*pi);

% 转换为齐次坐标
points_surface = [X_orig(:), Y_orig(:), Z_orig(:), ones(size(X_orig(:)))];
points_curve = [x_curve(:), y_curve(:), z_curve(:), ones(size(x_curve(:)))];

%% 3. 应用各种变换并可视化
fprintf('\n===== 应用变换并可视化 =====\n');

% 定义绘图函数
function plot_transform(X, Y, Z, x_curve, y_curve, z_curve, title_str, fig_name)
    figure('Name', fig_name, 'Position', [100, 100, 800, 600]);
    surf(X, Y, Z, 'FaceAlpha', 0.7, 'EdgeColor', 'none');
    hold on;
    plot3(x_curve, y_curve, z_curve, 'r-', 'LineWidth', 2);
    title(title_str, 'FontSize', 14);
    xlabel('X'); ylabel('Y'); zlabel('Z');
    axis equal; grid on;
    view(30, 30);
    colormap('jet');
    colorbar;
end

% 原始图形
plot_transform(X_orig, Y_orig, Z_orig, x_curve, y_curve, z_curve, ...
              '原始图形', '原始图形');

% 平移变换
points_translated = (T * points_surface')';
X_trans = reshape(points_translated(:, 1), size(X_orig));
Y_trans = reshape(points_translated(:, 2), size(Y_orig));
Z_trans = reshape(points_translated(:, 3), size(Z_orig));

curve_translated = (T * points_curve')';
x_curve_trans = curve_translated(:, 1);
y_curve_trans = curve_translated(:, 2);
z_curve_trans = curve_translated(:, 3);

plot_transform(X_trans, Y_trans, Z_trans, x_curve_trans, y_curve_trans, z_curve_trans, ...
              '平移变换', '平移变换');

% 绕X轴旋转
points_rotated_x = (Rx * points_surface')';
X_rot_x = reshape(points_rotated_x(:, 1), size(X_orig));
Y_rot_x = reshape(points_rotated_x(:, 2), size(Y_orig));
Z_rot_x = reshape(points_rotated_x(:, 3), size(Z_orig));

curve_rotated_x = (Rx * points_curve')';
x_curve_rot_x = curve_rotated_x(:, 1);
y_curve_rot_x = curve_rotated_x(:, 2);
z_curve_rot_x = curve_rotated_x(:, 3);

plot_transform(X_rot_x, Y_rot_x, Z_rot_x, x_curve_rot_x, y_curve_rot_x, z_curve_rot_x, ...
              '绕X轴旋转', '绕X轴旋转');

% 绕Y轴旋转
points_rotated_y = (Ry * points_surface')';
X_rot_y = reshape(points_rotated_y(:, 1), size(X_orig));
Y_rot_y = reshape(points_rotated_y(:, 2), size(Y_orig));
Z_rot_y = reshape(points_rotated_y(:, 3), size(Z_orig));

curve_rotated_y = (Ry * points_curve')';
x_curve_rot_y = curve_rotated_y(:, 1);
y_curve_rot_y = curve_rotated_y(:, 2);
z_curve_rot_y = curve_rotated_y(:, 3);

plot_transform(X_rot_y, Y_rot_y, Z_rot_y, x_curve_rot_y, y_curve_rot_y, z_curve_rot_y, ...
              '绕Y轴旋转', '绕Y轴旋转');

% 绕Z轴旋转
points_rotated_z = (Rz * points_surface')';
X_rot_z = reshape(points_rotated_z(:, 1), size(X_orig));
Y_rot_z = reshape(points_rotated_z(:, 2), size(Y_orig));
Z_rot_z = reshape(points_rotated_z(:, 3), size(Z_orig));

curve_rotated_z = (Rz * points_curve')';
x_curve_rot_z = curve_rotated_z(:, 1);
y_curve_rot_z = curve_rotated_z(:, 2);
z_curve_rot_z = curve_rotated_z(:, 3);

plot_transform(X_rot_z, Y_rot_z, Z_rot_z, x_curve_rot_z, y_curve_rot_z, z_curve_rot_z, ...
              '绕Z轴旋转', '绕Z轴旋转');

% 伸缩变换
points_scaled = (S * points_surface')';
X_scaled = reshape(points_scaled(:, 1), size(X_orig));
Y_scaled = reshape(points_scaled(:, 2), size(Y_orig));
Z_scaled = reshape(points_scaled(:, 3), size(Z_orig));

curve_scaled = (S * points_curve')';
x_curve_scaled = curve_scaled(:, 1);
y_curve_scaled = curve_scaled(:, 2);
z_curve_scaled = curve_scaled(:, 3);

plot_transform(X_scaled, Y_scaled, Z_scaled, x_curve_scaled, y_curve_scaled, z_curve_scaled, ...
              '伸缩变换', '伸缩变换');

% 投影到XY平面
points_projected = (P_xy * points_surface')';
X_proj = reshape(points_projected(:, 1), size(X_orig));
Y_proj = reshape(points_projected(:, 2), size(Y_orig));
Z_proj = reshape(points_projected(:, 3), size(Z_orig));

curve_projected = (P_xy * points_curve')';
x_curve_proj = curve_projected(:, 1);
y_curve_proj = curve_projected(:, 2);
z_curve_proj = curve_projected(:, 3);

plot_transform(X_proj, Y_proj, Z_proj, x_curve_proj, y_curve_proj, z_curve_proj, ...
              '投影到XY平面', '投影到XY平面');

% 关于原点对称
points_mirrored_orig = (M_origin * points_surface')';
X_mir_orig = reshape(points_mirrored_orig(:, 1), size(X_orig));
Y_mir_orig = reshape(points_mirrored_orig(:, 2), size(Y_orig));
Z_mir_orig = reshape(points_mirrored_orig(:, 3), size(Z_orig));

curve_mirrored_orig = (M_origin * points_curve')';
x_curve_mir_orig = curve_mirrored_orig(:, 1);
y_curve_mir_orig = curve_mirrored_orig(:, 2);
z_curve_mir_orig = curve_mirrored_orig(:, 3);

plot_transform(X_mir_orig, Y_mir_orig, Z_mir_orig, x_curve_mir_orig, y_curve_mir_orig, z_curve_mir_orig, ...
              '关于原点对称', '关于原点对称');

% 关于XY平面对称
points_mirrored_xy = (M_xy * points_surface')';
X_mir_xy = reshape(points_mirrored_xy(:, 1), size(X_orig));
Y_mir_xy = reshape(points_mirrored_xy(:, 2), size(Y_orig));
Z_mir_xy = reshape(points_mirrored_xy(:, 3), size(Z_orig));

curve_mirrored_xy = (M_xy * points_curve')';
x_curve_mir_xy = curve_mirrored_xy(:, 1);
y_curve_mir_xy = curve_mirrored_xy(:, 2);
z_curve_mir_xy = curve_mirrored_xy(:, 3);

plot_transform(X_mir_xy, Y_mir_xy, Z_mir_xy, x_curve_mir_xy, y_curve_mir_xy, z_curve_mir_xy, ...
              '关于XY平面对称', '关于XY平面对称');

% 组合变换：平移+旋转+伸缩
T_combined = T * Rx * S;  % 组合变换矩阵
points_combined = (T_combined * points_surface')';
X_comb = reshape(points_combined(:, 1), size(X_orig));
Y_comb = reshape(points_combined(:, 2), size(Y_orig));
Z_comb = reshape(points_combined(:, 3), size(Z_orig));

curve_combined = (T_combined * points_curve')';
x_curve_comb = curve_combined(:, 1);
y_curve_comb = curve_combined(:, 2);
z_curve_comb = curve_combined(:, 3);

plot_transform(X_comb, Y_comb, Z_comb, x_curve_comb, y_curve_comb, z_curve_comb, ...
              '组合变换(平移+旋转+伸缩)', '组合变换');

% 创建一个更复杂的曲面：环面
figure('Name', '环面变换对比', 'Position', [100, 100, 1200, 500]);

% 原始环面
subplot(1, 2, 1);
u = linspace(0, 2*pi, 30);
v = linspace(0, 2*pi, 20);
[U, V] = meshgrid(u, v);
R = 3; r = 1;  % 大半径和小半径
X_torus = (R + r*cos(V)) .* cos(U);
Y_torus = (R + r*cos(V)) .* sin(U);
Z_torus = r * sin(V);

surf(X_torus, Y_torus, Z_torus, 'FaceAlpha', 0.7, 'EdgeColor', 'none');
hold on;
plot3(x_curve, y_curve, z_curve, 'r-', 'LineWidth', 2);
title('环面(原始)', 'FontSize', 14);
xlabel('X'); ylabel('Y'); zlabel('Z');
axis equal; grid on;
view(30, 30);
colormap('jet');
colorbar;

% 变换后的环面
subplot(1, 2, 2);
points_torus = [X_torus(:), Y_torus(:), Z_torus(:), ones(size(X_torus(:)))];
points_torus_transformed = (T_combined * points_torus')';
X_torus_trans = reshape(points_torus_transformed(:, 1), size(X_torus));
Y_torus_trans = reshape(points_torus_transformed(:, 2), size(Y_torus));
Z_torus_trans = reshape(points_torus_transformed(:, 3), size(Z_torus));

surf(X_torus_trans, Y_torus_trans, Z_torus_trans, 'FaceAlpha', 0.7, 'EdgeColor', 'none');
hold on;
plot3(x_curve_comb, y_curve_comb, z_curve_comb, 'r-', 'LineWidth', 2);
title('变换后的环面', 'FontSize', 14);
xlabel('X'); ylabel('Y'); zlabel('Z');
axis equal; grid on;
view(30, 30);
colormap('jet');
colorbar;

%% 4. 输出变换矩阵信息
fprintf('\n===== 变换效果总结 =====\n');
fprintf('1. 平移变换：将图形在空间中移动位置，不改变形状和大小\n');
fprintf('2. 旋转变换：绕坐标轴旋转图形，保持形状和大小不变\n');
fprintf('3. 伸缩变换：沿坐标轴方向缩放图形，可能改变形状\n');
fprintf('4. 投影变换：将三维图形投影到二维平面\n');
fprintf('5. 对称变换：关于点或平面对称，保持形状和大小\n');
fprintf('6. 组合变换：多个变换的复合效果\n');

fprintf('\n程序运行完成！请观察图形窗口中的变换效果。\n');