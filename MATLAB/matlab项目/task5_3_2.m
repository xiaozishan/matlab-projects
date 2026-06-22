%% ===== 变换矩阵定义 =====
% 数学原理：三维空间中的线性变换可以用3×3矩阵表示
% 对于任意点P(x,y,z)，变换后的点P' = T × P，其中T是变换矩阵

% 1. 平移向量 - 虽然平移不是线性变换，但可以通过向量加法实现
% 数学原理：P' = P + d，其中d是平移向量[dx,dy,dz]
pingyi=[2; 4; 5];  % 沿x轴平移2，y轴平移4，z轴平移5

% 2. 旋转角度定义（弧度制）
% 数学原理：旋转矩阵基于欧拉旋转公式，保持向量长度不变
thata=pi/6;   % 30度，用于Y轴旋转
alpha=pi/3;   % 60度，用于X轴旋转  
gama=pi/5;    % 36度，用于Z轴旋转

% 3. 绕Z轴旋转矩阵
% 数学原理：在XY平面内逆时针旋转角度gama
% 旋转公式：
% x' = x*cos(θ) - y*sin(θ)
% y' = x*sin(θ) + y*cos(θ) 
% z' = z (Z坐标不变)
xuanzhuan_z=[cos(gama) -sin(gama) 0
            sin(gama)  cos(gama) 0
            0         0         1];

% 4. 绕X轴旋转矩阵
% 数学原理：在YZ平面内逆时针旋转角度alpha
% 旋转公式：
% y' = y*cos(θ) - z*sin(θ)
% z' = y*sin(θ) + z*cos(θ)
% x' = x (X坐标不变)
xuanzhuan_x=[1  0          0
            0  cos(alpha) -sin(alpha)
            0  sin(alpha)  cos(alpha)];

% 5. 绕Y轴旋转矩阵
% 数学原理：在XZ平面内逆时针旋转角度thata
% 旋转公式：
% x' = x*cos(θ) + z*sin(θ)
% z' = -x*sin(θ) + z*cos(θ)
% y' = y (Y坐标不变)
xuanzhuan_y=[cos(thata)  0  sin(thata)
            0          1  0
           -sin(thata) 0  cos(thata)];

% 6. 投影到XY平面矩阵
% 数学原理：正交投影，将三维点投影到二维平面
% 投影公式：x' = x, y' = y, z' = 0
touying_xy=[1 0 0
           0 1 0
           0 0 0];

% 7. 关于原点对称矩阵
% 数学原理：中心对称变换，每个点关于原点对称
% 对称公式：x' = -x, y' = -y, z' = -z
duicheng_x=[-1  0  0
           0 -1  0
           0  0 -1];
%% ===== 单叶双曲面参数化 =====
% 数学原理：单叶双曲面是二次曲面，标准方程为 x²/a² + y²/b² - z²/c² = 1
% 参数化方法：使用双曲函数和三角函数的乘积
% 参数方程：
% x = a·cosh(v)·cos(u)
% y = b·cosh(v)·sin(u) 
% z = c·sinh(v)
% 其中 u ∈ [0,2π] 是方位角，v ∈ [-∞,+∞] 控制双曲面的"腰部"大小

u = linspace(0, 2*pi, 50);  % 方位角参数，控制绕Z轴的旋转
v = linspace(-2, 2, 25);    % 双曲参数，控制双曲面的开口大小
[U, V] = meshgrid(u, v);   % 创建参数网格

% 单叶双曲面参数方程
a_param = 2; b_param = 2; c_param = 1;  % 双曲面的半轴参数
x = a_param * cosh(V) .* cos(U);  % X方向：双曲余弦×余弦
y = b_param * cosh(V) .* sin(U);  % Y方向：双曲余弦×正弦  
z = c_param * sinh(V);             % Z方向：双曲正弦

%% ===== 坐标矩阵构造 =====
% 数学原理：将曲面离散化为点集，便于矩阵运算
% 每个点表示为列向量，所有点组成3×N矩阵
% N = 50×25 = 1250个点

% 将2D网格数据转换为1D点集
x_points = x(:);  % 展平为列向量
y_points = y(:);
z_points = z(:);

% 构造3×N坐标矩阵，每列代表一个点的[x;y;z]坐标
% 格式：a = [x1 x2 ... xN; y1 y2 ... yN; z1 z2 ... zN]
a = [x_points'; y_points'; z_points'];

%% ===== 变换应用 =====
% 数学原理：矩阵乘法实现线性变换，向量加法实现平移
% 对于旋转变换：P' = R × P
% 对于平移变换：P' = P + d
% 其中P是原始坐标矩阵，R是旋转矩阵，d是平移向量

% 1. 绕Z轴旋转变换
% 数学原理：在XY平面内旋转所有点，保持Z坐标不变
a1 = xuanzhuan_z * a;

% 2. 绕X轴旋转变换  
% 数学原理：在YZ平面内旋转所有点，保持X坐标不变
a2 = xuanzhuan_x * a;

% 3. 绕Y轴旋转变换
% 数学原理：在XZ平面内旋转所有点，保持Y坐标不变
a3 = xuanzhuan_y * a;

% 4. 平移变换
% 数学原理：向每个坐标分量添加对应的平移量
% 使用repmat将平移向量扩展到与点集相同的维度
a4 = a + repmat(pingyi, 1, size(a, 2));

% 5. 投影变换
% 数学原理：将所有点投影到XY平面，Z坐标归零
a5 = touying_xy * a;

% 绘制原始图形和变换后的图形

%% ===== 绘图函数定义 =====
% 数学原理：将变换后的点集重新组织为网格形式进行曲面绘制
% 关键步骤：坐标重构 → 曲面绘制 → 可视化设置

function plot_hyperboloid(x_coords, y_coords, z_coords, title_str, fig_name)
    % 创建图形窗口
    figure('Name', fig_name, 'Position', [100, 100, 800, 600]);
    
    % ===== 坐标重构 =====
    % 数学原理：将线性变换后的点集(1×N向量)重新组织为原始网格形式
    % 这样可以保持曲面的拓扑结构，便于正确绘制
    u = linspace(0, 2*pi, 50);   % 原始参数网格
    v = linspace(-2, 2, 25);
    [U, V] = meshgrid(u, v);
    
    % 将变换后的坐标向量重构为原始网格尺寸(25×50)
    % 这一步确保曲面能正确显示，不会出现坐标错乱
    X_surf = reshape(x_coords, size(U));  % 重构X坐标网格
    Y_surf = reshape(y_coords, size(U));  % 重构Y坐标网格  
    Z_surf = reshape(z_coords, size(U));  % 重构Z坐标网格
    
    % ===== 曲面绘制 =====
    % 数学原理：使用MATLAB的surf函数绘制参数曲面
    % surf(X,Y,Z)将三维网格数据渲染为彩色曲面
    surf(X_surf, Y_surf, Z_surf, 'FaceAlpha', 0.8, 'EdgeColor', 'none');
    
    % ===== 可视化设置 =====
    title(title_str, 'FontSize', 14);           % 设置标题
    xlabel('X轴', 'FontSize', 12);              % 设置坐标轴标签
    ylabel('Y轴', 'FontSize', 12);
    zlabel('Z轴', 'FontSize', 12);
    grid on;                                   % 显示网格线
    axis equal;                                % 保持坐标轴比例一致
    view(30, 30);                              % 设置观察视角(方位角30°,仰角30°)
    colormap('jet');                           % 设置颜色映射
    colorbar;                                  % 显示颜色标尺
end

%% ===== 变换效果可视化 =====
% 数学原理：通过对比不同变换结果，理解几何变换对曲面形状的影响
% 每个变换保持或改变曲面的特定几何性质

% 1. 原始单叶双曲面 - 作为参考基准
% 几何性质：中心对称，腰部最窄，向两端逐渐扩大
plot_hyperboloid(a(1,:), a(2,:), a(3,:), '原始单叶双曲面', '原始单叶双曲面');

% 2. 绕Z轴旋转 (36°)
% 数学效果：在水平面内旋转曲面，保持垂直方向不变
% 几何性质：形状完全不变，只是方位角改变
plot_hyperboloid(a1(1,:), a1(2,:), a1(3,:), '绕Z轴旋转(36°)', '绕Z轴旋转');

% 3. 绕X轴旋转 (60°)  
% 数学效果：在前后方向倾斜曲面，改变Z轴方向
% 几何性质：双曲面的"腰部"发生倾斜，整体形状改变
plot_hyperboloid(a2(1,:), a2(2,:), a2(3,:), '绕X轴旋转(60°)', '绕X轴旋转');

% 4. 绕Y轴旋转 (30°)
% 数学效果：在左右方向倾斜曲面，改变X轴方向  
% 几何性质：双曲面相对于观察者发生倾斜
plot_hyperboloid(a3(1,:), a3(2,:), a3(3,:), '绕Y轴旋转(30°)', '绕Y轴旋转');

% 5. 平移变换 ([2,4,5])
% 数学效果：将整个曲面在空间中移动，不改变形状和方向
% 几何性质：形状、大小、方向完全不变，只是位置改变
plot_hyperboloid(a4(1,:), a4(2,:), a4(3,:), '平移变换[2,4,5]', '平移变换');

% 6. 投影到XY平面
% 数学效果：将三维曲面压缩为二维，丢失Z轴信息
% 几何性质：双曲面变成椭圆形区域，空间结构丢失
plot_hyperboloid(a5(1,:), a5(2,:), a5(3,:), '投影到XY平面', '投影到XY平面');

%% ===== 变换矩阵输出与解释 =====
% 数学原理：矩阵的数值体现了变换的具体参数
% 通过观察矩阵元素，可以验证变换的正确性

fprintf('\n===== 变换矩阵数学分析 =====\n');

% 平移变换分析
fprintf('\n【平移变换】\n');
fprintf('数学原理：P'' = P + d，其中d = [%.1f, %.1f, %.1f]^T\n', pingyi(1), pingyi(2), pingyi(3));
fprintf('几何意义：将曲面沿各坐标轴平移指定距离\n');

% Z轴旋转分析
fprintf('\n【绕Z轴旋转矩阵】(角度: %.1f°)\n', rad2deg(gama));
fprintf('数学原理：在XY平面内旋转，保持Z坐标不变\n');
fprintf('矩阵形式：\n');
disp(xuanzhuan_z);
fprintf('验证：cos²(%.1f°) + sin²(%.1f°) = %.4f (应等于1)\n', rad2deg(gama), rad2deg(gama), cos(gama)^2 + sin(gama)^2);

% X轴旋转分析  
fprintf('\n【绕X轴旋转矩阵】(角度: %.1f°)\n', rad2deg(alpha));
fprintf('数学原理：在YZ平面内旋转，保持X坐标不变\n');
fprintf('矩阵形式：\n');
disp(xuanzhuan_x);
fprintf('验证：cos²(%.1f°) + sin²(%.1f°) = %.4f (应等于1)\n', rad2deg(alpha), rad2deg(alpha), cos(alpha)^2 + sin(alpha)^2);

% Y轴旋转分析
fprintf('\n【绕Y轴旋转矩阵】(角度: %.1f°)\n', rad2deg(thata));
fprintf('数学原理：在XZ平面内旋转，保持Y坐标不变\n');
fprintf('矩阵形式：\n');
disp(xuanzhuan_y);
fprintf('验证：cos²(%.1f°) + sin²(%.1f°) = %.4f (应等于1)\n', rad2deg(thata), rad2deg(thata), cos(thata)^2 + sin(thata)^2);

% 投影变换分析
fprintf('\n【投影到XY平面矩阵】\n');
fprintf('数学原理：正交投影，P'' = [x, y, 0]^T\n');
fprintf('矩阵形式：\n');
disp(touying_xy);
fprintf('几何意义：将三维空间压缩到二维平面\n');

fprintf('\n===== 程序运行完成 =====\n');
fprintf('请观察各图形窗口中单叶双曲面的变换效果\n');
