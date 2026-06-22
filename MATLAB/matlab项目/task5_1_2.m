alpha1=[25 ,31 ,17 ,43];
alpha2=[75 ,94 ,53 ,132];
alpha3=[75,94,54,134];
alpha4=[25,32,20,48];
a=[rot90(alpha1) rot90(alpha2) rot90(alpha3) rot90(alpha4)]
rank(a)
rref(a)