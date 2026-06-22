t= 1 : 0.001 :1000;
x= 10.^(2-1*t);
y= x.^(x);
plot(x,y)
axis equal