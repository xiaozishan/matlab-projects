max=100000;
a=[];
for n=2:max
    b=[];
    for i=1:n/2
        if mod(n,i)==0
            b=[b,i];
        end
    end
    if sum(b)==n
        a=[a,n]
    end
end