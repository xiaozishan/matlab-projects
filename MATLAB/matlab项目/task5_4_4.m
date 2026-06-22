f=rand(3);
a=orth(f)
x=[1;2;3]
x0=x
n=1999;
for k=0:n
    x=a*x;
    x0=[x0,x];
end
plot3(x0(1,:),x0(2,:),x0(3,:))

