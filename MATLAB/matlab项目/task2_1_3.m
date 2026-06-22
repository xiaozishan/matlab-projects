x = -10:0.1:10;
y = -10:0.1:10;
[xb,yb]=meshgrid(x,y);
zb = sqrt(xb.^2 + yb.^2);
surf(xb,yb,zb)
