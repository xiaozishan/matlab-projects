t1= 0: 0.001: pi/2-0.001;
t2= pi/2+0.001: 0.01: 3*pi/2-0.001;
t3= 3*pi/2+0.01: 0.01: 2*pi-0.001;
t=[t1, t2, t3];
a= 1;
x= 2*a*(sin(t).^2);
y= 2*a*(sin(t).^2).*tan(t);
plot(x,y)
xlabel('x')
ylabel('y')
axis equal