pingyi=[2; 4; 5];
thata=pi/6;
alpha=pi/3;
gama=pi/5;
xuanzhuan_z=[cos(gama) -sin(gama) 0
    sin(gama) cos(gama) 0
    0 0 1];
xuanzhuan_x=[1 0 0
     0 cos(alpha) -sin(alpha)
     0 sin(alpha) cos(alpha)];
xuanzhuan_y=[cos(thata) 0 -sin(thata)
    0 1 0
    sin(thata) 0 cos(thata)];
touying_xy=[1 0 0
    0 1 0
    0 0 0];

% 创建测试数据
u = linspace(0, 2*pi, 10);
v = linspace(-2, 2, 5);
[U, V] = meshgrid(u, v);

a_param = 2; b_param = 2; c_param = 1;
x = a_param * cosh(V) .* cos(U);
y = b_param * cosh(V) .* sin(U);
z = c_param * sinh(V);

x_points = x(:);
y_points = y(:);
z_points = z(:);
a = [x_points; y_points; z_points];

fprintf('xuanzhuan_z 矩阵大小: %d x %d\n', size(xuanzhuan_z, 1), size(xuanzhuan_z, 2));
fprintf('a 矩阵大小: %d x %d\n', size(a, 1), size(a, 2));
if size(xuanzhuan_z, 2) == size(a, 1)
    fprintf('矩阵乘法是否兼容: 是\n');
else
    fprintf('矩阵乘法是否兼容: 否\n');
end