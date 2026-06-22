x= 0 : 0.001 :1;
y=(x-sin(x)).^(1./log(tan(x)-x));
plot(x,y)
axis equal
