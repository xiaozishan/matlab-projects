% 密立根油滴实验电荷量与电子数计算程序
clear; clc;

% --- 实验常数设置 (根据来源 [4, 5]) ---
eta = 1.83e-5;      % 空气黏度 (kg/(m·s))
rho = 980;          % 油与空气的密度差 (kg/m^3)
g = 9.80;           % 重力加速度 (m/s^2)
d = 5.00e-3;        % 极板间距 (m)
b = 8.23e-5;        % 修正常量 (hPa·m)
s = 2.00e-3;        % 油滴下落距离 (m)
e_std = 1.60e-19;   % 基本电荷公认值 (C) [3]

% --- 用户输入测量数据 ---
fprintf('请输入实验测量数据：\n');
U = input('1. 平衡电压 U (V): ');
t = input('2. 下落时间 t (s): ');
P = input('3. 当时大气压强 P (hPa): ');

% --- 1. 计算油滴半径 r (不含修正项，用于修正项内部) [1, 2] ---
% 公式 (3.7.6): r = sqrt(9*eta*s / (2*rho*g*t))
r = sqrt((9 * eta * s) / (2 * rho * g * t));

% --- 2. 计算油滴总电荷量 Q (含斯托克斯定律修正) [1, 2] ---
% 公式 (3.7.9): 使用修正后的公式计算 Q
term1 = (18 * pi * (eta^1.5)) / sqrt(2 * rho * g);
term2 = d / U;
term3 = ((s / t) / (1 + b / (r * P)))^1.5;
Q = term1 * term2 * term3;

% --- 3. 验证电荷量子性：计算电子个数 n [3] ---
% 采用"倒过来验证法"，对 Q/e_std 进行取整
n = round(Q / e_std);

% --- 4. 计算实验测得的基本电荷值 e_exp 和误差率 [3] ---
if n > 0
    e_exp = Q / n;
    error_rate = abs(e_exp - e_std) / e_std * 100;
else
    e_exp = 0;
    error_rate = 100;
end

% --- 输出结果 ---
fprintf('\n--- 计算结果 ---\n');
fprintf('油滴总电荷量 Q: %.4e C\n', Q);
fprintf('含电子个数 n: %d 个\n', n);
fprintf('实验测得基本电荷值 e: %.4e C\n', e_exp);
fprintf('相对误差率: %.2f%%\n', error_rate);

