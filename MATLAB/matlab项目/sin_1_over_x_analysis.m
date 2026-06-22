% 函数f(x) = sin(1/x)/x 当x趋于0时的行为分析
% 说明当x→0时它是无界量，不是无穷大量

clear all;
close all;
clc;

% 设置x值序列
x_values = [0.1, 0.01, 0.001, 0.0001];

% 计算对应的函数值
fprintf('函数f(x) = sin(1/x)/x的计算结果：\n');
fprintf('x\t\tf(x)\n');
fprintf('----------------------------\n');

for i = 1:length(x_values)
    x = x_values(i);
    f_x = sin(1/x)/x;
    fprintf('%.4f\t\t%.6f\n', x, f_x);
end

% 创建更密集的x值用于绘图
x1 = linspace(0.1, 0.001, 1000);
x2 = linspace(0.01, 0.0001, 1000);
x3 = linspace(0.001, 0.00001, 1000);

% 计算对应的函数值
f1 = sin(1./x1)./x1;
f2 = sin(1./x2)./x2;
f3 = sin(1./x3)./x3;

% 创建图形
figure('Position', [100, 100, 1200, 800]);

% 第一个子图：较大范围的x值
subplot(2, 2, 1);
plot(x1, f1, 'b-', 'LineWidth', 1.5);
grid on;
title('f(x) = sin(1/x)/x, x ∈ [0.001, 0.1]');
xlabel('x');
ylabel('f(x)');
ylim([-100, 100]);

% 第二个子图：中等范围的x值
subplot(2, 2, 2);
plot(x2, f2, 'r-', 'LineWidth', 1.5);
grid on;
title('f(x) = sin(1/x)/x, x ∈ [0.0001, 0.01]');
xlabel('x');
ylabel('f(x)');
ylim([-1000, 1000]);

% 第三个子图：很小范围的x值
subplot(2, 2, 3);
plot(x3, f3, 'g-', 'LineWidth', 1.5);
grid on;
title('f(x) = sin(1/x)/x, x ∈ [0.00001, 0.001]');
xlabel('x');
ylabel('f(x)');
ylim([-10000, 10000]);

% 第四个子图：对数坐标显示
subplot(2, 2, 4);
semilogx([x1, x2, x3], [f1, f2, f3], 'm-', 'LineWidth', 1);
grid on;
title('f(x) = sin(1/x)/x (对数坐标)');
xlabel('x (log scale)');
ylabel('f(x)');
ylim([-1000, 1000]);

% 保存图形
saveas(gcf, 'sin_1_over_x_analysis.png');

% 创建更精细的分析图形
figure('Position', [200, 200, 1400, 600]);

% 分析函数在x→0时的振荡行为
x_fine = linspace(0.0001, 0.001, 10000);
f_fine = sin(1./x_fine)./x_fine;

% 寻找极大值和极小值
[peaks, locs] = findpeaks(f_fine);
[valleys, valley_locs] = findpeaks(-f_fine);
valleys = -valleys;

% 绘制详细图形
subplot(1, 2, 1);
plot(x_fine, f_fine, 'b-', 'LineWidth', 0.8);
hold on;
plot(x_fine(locs), peaks, 'ro', 'MarkerSize', 6, 'LineWidth', 2);
plot(x_fine(valley_locs), valleys, 'go', 'MarkerSize', 6, 'LineWidth', 2);
grid on;
title('f(x) = sin(1/x)/x 的振荡行为');
xlabel('x');
ylabel('f(x)');
legend('函数曲线', '极大值点', '极小值点', 'Location', 'best');

% 分析极值的趋势
subplot(1, 2, 2);
plot(x_fine(locs), abs(peaks), 'ro-', 'MarkerSize', 4, 'LineWidth', 1.5);
hold on;
plot(x_fine(valley_locs), abs(valleys), 'go-', 'MarkerSize', 4, 'LineWidth', 1.5);
grid on;
title('|极值| 随 x 的变化趋势');
xlabel('x');
ylabel('|极值|');
legend('极大值绝对值', '极小值绝对值', 'Location', 'best');

% 理论分析：当x→0时，1/x→∞，sin(1/x)在[-1,1]之间振荡
% 因此f(x) = sin(1/x)/x的振幅为1/|x|→∞，但函数值本身不趋于∞

fprintf('\n=== 理论分析 ===\n');
fprintf('当x→0时：\n');
fprintf('1. 1/x → ∞\n');
fprintf('2. sin(1/x) 在 [-1, 1] 之间振荡\n');
fprintf('3. f(x) = sin(1/x)/x 的振幅为 1/|x| → ∞\n');
fprintf('4. 但函数值在 [-1/x, 1/x] 之间振荡，不趋于单一的无穷大值\n');
fprintf('5. 因此f(x)是无界量，但不是无穷大量\n');

% 寻找特殊的x值使sin(1/x) = ±1
fprintf('\n=== 特殊点分析 ===\n');
fprintf('当sin(1/x) = 1时，f(x) = 1/x\n');
fprintf('当sin(1/x) = -1时，f(x) = -1/x\n');
fprintf('当sin(1/x) = 0时，f(x) = 0\n');

% 找一些具体的特殊点
for k = 1:5
    x_special = 1/((2*k-1)*pi/2);  % sin(1/x) = ±1的点
    if x_special > 0.0001 && x_special < 0.1
        f_special = sin(1/x_special)/x_special;
        fprintf('x = %.6f, 1/x = %.6f, sin(1/x) = %.6f, f(x) = %.6f\n', ...
                x_special, 1/x_special, sin(1/x_special), f_special);
    end
end

% 保存第二个图形
saveas(gcf, 'sin_1_over_x_detailed.png');

fprintf('\n图形已保存为：\n');
fprintf('1. sin_1_over_x_analysis.png - 基本分析图形\n');
fprintf('2. sin_1_over_x_detailed.png - 详细振荡分析\n');

% 结论
fprintf('\n=== 结论 ===\n');
fprintf('函数f(x) = sin(1/x)/x当x→0时：\n');
fprintf('1. 是无界量：函数值的绝对值可以任意大\n');
fprintf('2. 不是无穷大量：函数值不趋于单一的无穷大值\n');
fprintf('3. 函数在x=0附近无限振荡，振幅趋于无穷大\n');
fprintf('4. 函数在x=0处无极限\n');