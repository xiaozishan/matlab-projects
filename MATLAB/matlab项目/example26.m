x=-4:0.1:4;
y=x;
[mx,my]=meshgrid(x,y);
mz=mx.^2-my.^2;%绘制马鞍曲面
ix=find(mx==2);%绘制x=2的平面
px=2* ones(1,length(ix));%产生与ix同维数的元素都是z的数组
py=my(ix);
pz=mz(ix);
subplot (1,2,1)
hold on
mesh(mx,my,mz)
p1ot3 (px, py',pz','m*')% py'表示py的转置， pz'表示Pz的转置
subplot (1,2,2)
plot3 (px,py',pz')
figure(2)
iy=find(my==1);%绘制y=1的平面
py=ones(1,length(iy));
px=mx(iy);
pz=mz(iy);
hold on
mesh(mx,my,mz)
plot3 (px,py,pz','m*3')
x=-4:0.001:4;
z=-10:0.1:10;
[mmx,mmz]=meshgrid(x,z);
mmy=sqrt (mmx.^2 -mmz);
iz= find(mmz ==3);%绘制z=3的平面
pz=(3*ones(1,length(iz)));
px=mmx(iz);
py=mmy(iz);
ss=find (px.^2-pz<0);
py(ss)=NaN;
hold on
mesh(mx,my,mz)
p1ot3(px,py, pz,'m*')
plot3(px,-py,pz,' m*')
