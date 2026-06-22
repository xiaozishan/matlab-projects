a=0:pi/50:2*pi;
b=0:pi/100:pi;
[A, B]=meshgrid(a,b);
r=2;
x=r*sin(B).*cos(A);
y=r*sin(B).*sin(A);
z=r*cos(B);
f = (x - 1).^2 + y.^2 <= 0.9999999999999;
x1=x .*f;
y1=y .*f;
z1=z .*f;
x1(f==0)=NaN;
y1(f==0)=NaN;
z1(f==0)=NaN;
figure
surf(x1,y1,z1)
axis equal