a=rand(4)
zzs=[];
for i = 1:4
    zzs=[zzs,det(a(1:i,1:i))];
end
zzs