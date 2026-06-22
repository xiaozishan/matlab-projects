clear; clc; close all;
f = @(x) exp(sin(x)) .* cos(2*x);
a = 0; b = pi/2;

fprintf('========== P153 题2(3) 数值积分 ==========\n\n');

fprintf('integral:\n');
tic; I1 = integral(f, a, b, 'RelTol', 1e-10, 'AbsTol', 1e-12); t1 = toc;
fprintf('  结果 = %.15f  耗时 = %.6f s\n\n', I1, t1);

fprintf('quad:\n');
tic; I2 = quad(f, a, b, 1e-10); t2 = toc;
fprintf('  结果 = %.15f  误差 = %.2e  耗时 = %.6f s\n\n', I2, abs(I2-I1), t2);

fprintf('复合梯形 n=1000:\n');
n_trap = 1000;
tic; h = (b-a)/n_trap; x = a:h:b; y = f(x);
I3 = h*(0.5*y(1) + sum(y(2:end-1)) + 0.5*y(end)); t3 = toc;
fprintf('  结果 = %.15f  误差 = %.2e  耗时 = %.6f s\n\n', I3, abs(I3-I1), t3);

fprintf('复合Simpson n=500:\n');
n_simp = 500;
tic; h = (b-a)/n_simp; x = a:h:b; y = f(x);
I4 = h/3*(y(1)+y(end)+4*sum(y(2:2:end-1))+2*sum(y(3:2:end-2))); t4 = toc;
fprintf('  结果 = %.15f  误差 = %.2e  耗时 = %.6f s\n\n', I4, abs(I4-I1), t4);

fprintf('Gauss-Legendre n=5:\n');
xi5 = [-0.906179845938664, -0.538469310105683, 0, 0.538469310105683, 0.906179845938664];
wi5 = [0.236926885056189, 0.478628670499366, 0.568888888888889, 0.478628670499366, 0.236926885056189];
tic; t_gl = (b-a)/2*xi5 + (a+b)/2; I5 = (b-a)/2*sum(wi5.*f(t_gl)); t5 = toc;
fprintf('  结果 = %.15f  误差 = %.2e  耗时 = %.6f s\n\n', I5, abs(I5-I1), t5);

fprintf('Gauss-Legendre n=10:\n');
xi10 = [-0.973906528517172, -0.865063366688985, -0.679409568299024, -0.433395394129247, -0.148874338981631, ...
         0.148874338981631,  0.433395394129247,  0.679409568299024,  0.865063366688985,  0.973906528517172];
wi10 = [0.066671344308688, 0.149451349150581, 0.219086362515982, 0.269266719309996, 0.295524224714753, ...
        0.295524224714753, 0.269266719309996, 0.219086362515982, 0.149451349150581, 0.066671344308688];
tic; t_gl10 = (b-a)/2*xi10+(a+b)/2; I6 = (b-a)/2*sum(wi10.*f(t_gl10)); t6 = toc;
fprintf('  结果 = %.15f  误差 = %.2e  耗时 = %.6f s\n\n', I6, abs(I6-I1), t6);

fprintf('========== 对比 ==========\n');
fprintf('%-26s %-20s %-10s\n', '方法', '结果', '误差');
fprintf('%-26s %-20.15f %-10s\n', 'integral', I1, '—');
fprintf('%-26s %-20.15f %-10.2e\n', 'quad', I2, abs(I2-I1));
fprintf('%-26s %-20.15f %-10.2e\n', '复合梯形(n=1000)', I3, abs(I3-I1));
fprintf('%-26s %-20.15f %-10.2e\n', '复合Simpson(n=500)', I4, abs(I4-I1));
fprintf('%-26s %-20.15f %-10.2e\n', 'Gauss-Legendre(n=5)', I5, abs(I5-I1));
fprintf('%-26s %-20.15f %-10.2e\n', 'Gauss-Legendre(n=10)', I6, abs(I6-I1));

figure('Color','w','Position',[100 100 800 500]);
xx = linspace(a,b,1000); yy = f(xx);
plot(xx,yy,'b-','LineWidth',2); grid on;
xlabel('x','FontSize',14); ylabel('f(x)','FontSize',14);
hold on;
fill([xx,fliplr(xx)],[zeros(size(yy)),fliplr(yy)],[0.7 0.8 1],'FaceAlpha',0.3,'EdgeColor','none');
set(gca,'FontSize',12);
