
[x,y,z] = meshgrid (-10 : 0.1 :10 , -10 : 0.1 :10 , -10 : 0.1 :10 );
f = x.^2 + y.^2 -(z.^2 + 1 ).^2;
isosurface(x,y,z,f,0);
axis equal