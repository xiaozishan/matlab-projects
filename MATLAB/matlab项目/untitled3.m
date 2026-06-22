x=rand(3,1)
T=rand(3)
tx=[];
for k=1:500
    x=T*x
    tx=[tx,x]
end
plot3(tx(1,:),tx(2,:),tx(3,:),"*")

   