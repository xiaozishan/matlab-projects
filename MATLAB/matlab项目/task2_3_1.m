x = -3 : 0.05 : 3 ;
y = x ;
[ mx , my ] = meshgrid ( x , y );
mz = 1/2*(mx.^2 + my.^2);
surf( mx , my , mz )
hold on
z1 = 1 ;
tol = 1e-2;
mask = abs (mz-z1)<tol;
xn = mx(mask);
yn = my(mask);
zn = mz(mask);
plot3 (xn,yn,zn,'r*')
