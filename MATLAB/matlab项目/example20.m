figure(1)
subplot (2,2,1)
[x,y,z]=cylinder(2,50);
surf(x,y,z);%绘制圆柱面
subplot (2,2,2)
R=[0 2];
[X, Y,Z]=cylinder(R);
surf(X,Y,Z);%绘制圆锥面
subplot (2,2,3)
t=-1:0.1:1;
R=t.^2+1;
[X,Y,Z]=cylinder(R);
surf(X,Y,Z);%绘制单叶双曲面
subplot (2,2,4)
[x ,Y,z]=sphere
surf (10*x+1,10*Y+1,10* z+1)%绘制球面半径为10球心坐标为(1,1,1)
axis equal
figure(2)
a=4;b=3;C=2;%绘制椭球面
surf(a*x, b*Y,C*z)
