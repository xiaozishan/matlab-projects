figure('Color','w'); hold on;
theta = linspace(0, 2*pi, 50);
x_cyl = 1 + cos(theta);  % 圆柱x坐标（圆心x=1）
y_cyl = sin(theta);      % 圆柱y坐标（半径1）
[Xc, Yc, Zc] = cylinder(ones(1,50), 50);  % 生成圆柱面
Xc = Xc + 1;  % 平移圆柱到x=1
surf(Xc, Yc, Zc, 'FaceColor','b','FaceAlpha',0.3,'EdgeAlpha',0.1);
[x, y] = meshgrid(linspace(-1,2,50)); 
z_cone = sqrt(x.^2 + y.^2);
surf(x, y, z_cone, 'FaceColor','r','FaceAlpha',0.3,'EdgeAlpha',0.1);

% （3）绘制z=0（xy平面）
z_xy = zeros(size(x));
surf(x, y, z_xy, 'FaceColor','g','FaceAlpha',0.5,'EdgeAlpha',0.1);

% （4）设置坐标轴与视角
axis equal; xlabel('X'); ylabel('Y'); zlabel('Z');
view(30, 30); title('题（2）区域');

