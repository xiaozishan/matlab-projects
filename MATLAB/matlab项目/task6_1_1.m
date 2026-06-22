a=[0,1;1,1];
x0=[1;1];
eig(a)
abs(eig(a))
x=[];
n=1000;
for k=1:n
    x0=a*x0;
    x=[x,x0];
end
plot(x)
