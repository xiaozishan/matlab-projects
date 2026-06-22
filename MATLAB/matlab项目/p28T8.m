x=1:0.001:3;
a=10.^(-x)
f=sin(1./a)./a
axis equal
plot(a,f,'b-', 'LineWidth', 1.5)