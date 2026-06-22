a=-2;b=2;c=-1;d=1;n=10;
x=linspace(a,b,n);
y=linspace(c,d,n);
[x,y]=meshgrid(x,y);
z=x.^2+y.^2
surf(x,y,z)