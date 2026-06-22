%% 实验十六：氯离子电极测定与 Ksp 计算 (自然对数 ln 版)
clear; clc;

% ================== 1. 标准曲线绘制 ==================
% 标准溶液浓度 C (mol/L) 和 对应电位 E (mV)
C_std = [1e-4, 2e-4, 1e-3, 2e-3, 1e-2, 2e-2]; 
E_std = [193.7, 183.4, 146.4, 129.1, 92.7, 75.7]; 

x_std = log(C_std); % 使用 lnC
y_std = E_std;

p = polyfit(x_std, y_std, 1);
Slope_ln = p(1);    % ln 斜率
Intercept = p(2);   % 截距

R_mat = corrcoef(x_std, y_std);
R2 = R_mat(1,2)^2;

% ================== 2. PbCl2 溶度积 Ksp 计算 ==================
% 实验参数：吸取 10.00mL 饱和液定容至 100mL 测量
E_sat_measured = 122.6; 

% a. 计算测量瓶中的浓度 (exp 反推)
C_flask = exp((E_sat_measured - Intercept) / Slope_ln); 

% b. 还原为原始饱和溶液浓度 (10倍还原)
C_Cl_sat_original = C_flask * (100.00 / 10.00); 

% c. 计算 Ksp = 0.5 * [Cl-]^3
Ksp = 0.5 * (C_Cl_sat_original^3);

% ================== 3. 水样中 Cl- 含量测定 ==================
V_sample = 50.00;    % 水样体积 (mL)
V_total = 100.00;    % 容量瓶总量 (mL)
C_s = 0.002;         % 标准液浓度 (mol/L)

V_add = [5.00, 7.50, 10.00]; 
E_measured = [178.2, 176.6, 171.9]; 

% 计算测量瓶中总浓度 C_found
C_found = exp((E_measured - Intercept) / Slope_ln); 
% 反推原水样浓度 (减去加入的标准液量)
C_water_array = (C_found * V_total - C_s * V_add) / V_sample;
C_water_avg = mean(C_water_array);

% ================== 4. 结果文本输出 ==================
fprintf('========== 实验数据处理结果 ==========\n');
fprintf('1. 标定结果: E = %.2f * lnC + %.2f\n', Slope_ln, Intercept);
fprintf('   相关系数 R^2 = %.4f\n', R2);
fprintf('2. PbCl2 饱和液 [Cl-]: %.4e mol/L\n', C_Cl_sat_original);
fprintf('   计算得到 Ksp = %.4e\n', Ksp);
fprintf('3. 水样 [Cl-] 平均值: %.4e mol/L\n', C_water_avg);
fprintf('======================================\n');

% ================== 5. 绘图部分 ==================
figure('Color', 'w', 'Units', 'normalized', 'Position', [0.1, 0.3, 0.7, 0.4]);

% 图1：标准曲线 (lnC 坐标)
subplot(1,2,1);
plot(x_std, y_std, 'ro', 'MarkerFaceColor', 'r', 'DisplayName', '标定数据'); hold on;
fplot(@(x) Slope_ln*x + Intercept, [min(x_std)-0.5, max(x_std)+0.5], 'b-', 'LineWidth', 1.5, 'DisplayName', '拟合直线');
grid on;
xlabel('ln(c_{Cl^-} / mol·L^{-1})'); ylabel('Potential E / mV');
title('氯离子电极标定曲线 (ln 坐标)');
legend('Location', 'northeast');

% 图2：水样测定结果对比
subplot(1,2,2);
b = bar(C_water_array, 0.5, 'FaceColor', [0.3 0.7 0.9]);
hold on;
% 画出平均值参考线
line([0, 4], [C_water_avg, C_water_avg], 'Color', 'r', 'LineStyle', '--', 'LineWidth', 1.5);
set(gca, 'XTickLabel', {'测定 1', '测定 2', '测定 3'});
ylabel('浓度 (mol/L)');
title('水样 Cl^- 浓度测定结果对比');
legend('单次测量值', '三次平均值', 'Location', 'southoutside');
grid on;
