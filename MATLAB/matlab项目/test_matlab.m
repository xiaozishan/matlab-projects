% 测试MATLAB脚本
% 绘制简单的正弦曲线

x = 0:0.1:2*pi;
y = sin(x);
plot(x, y);
title('正弦曲线');
xlabel('x');
ylabel('sin(x)');
grid on;
