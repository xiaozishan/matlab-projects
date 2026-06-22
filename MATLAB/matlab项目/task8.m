t= 1 : 0.001 :10;
x= 10.^(2-1*t);
y= (1./x).*sin(1./x);
plot (x,y)
axis equal