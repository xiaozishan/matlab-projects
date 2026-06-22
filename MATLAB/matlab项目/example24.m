x=-2:0.1:2;
y=x;
[xb,yb]=meshgrid(x,y);
zb =xb.^2+yb.^2;
surf(xb,yb,zb)
