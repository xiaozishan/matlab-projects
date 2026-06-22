h2=figure;
theta=0:pi/100:2*pi;
rho=sin(4*theta);
polarplot(theta,rho,'r')
title('polar');
set(h2,'linwidth',3)