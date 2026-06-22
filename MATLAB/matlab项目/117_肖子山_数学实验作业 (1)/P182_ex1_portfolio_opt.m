clear; clc; close all;
fprintf('========== P182 题1 投资组合优化 ==========\n\n');

r = [0.10, 0.15, 0.40]; sigma = [0.10, 0.05, 0.20]; r0 = 0.05;
fprintf('S1:%.0f%%,%.0f%%  S2:%.0f%%,%.0f%%  S3:%.0f%%,%.0f%%  存款:%.0f%%\n\n', ...
    r(1)*100,sigma(1)*100,r(2)*100,sigma(2)*100,r(3)*100,sigma(3)*100,r0*100);

fprintf('不同风险上限下最优投资比例:\n');
fprintf('%-8s %-10s %-10s %-10s %-10s %-10s\n','风险','存款','S1','S2','S3','收益率');

risk_levels = 0:0.01:0.20; opt_returns = zeros(size(risk_levels)); opt_x = zeros(length(risk_levels),4);
for i = 1:length(risk_levels)
    a = risk_levels(i);
    f_obj = -[r0, r(1), r(2), r(3)];
    Aeq = [1,1,1,1]; beq = 1;
    A_risk = [0,sigma(1),0,0; 0,0,sigma(2),0; 0,0,0,sigma(3)]; b_risk = [a;a;a];
    lb = [0,0,0,0];
    [x_opt, fval] = linprog(f_obj, A_risk, b_risk, Aeq, beq, lb, []);
    if ~isempty(x_opt)
        opt_returns(i) = -fval; opt_x(i,:) = x_opt;
        if mod(a,0.05)<0.01 || a==0.01 || a==0.20
            fprintf('%-8.2f %-10.4f %-10.4f %-10.4f %-10.4f %-10.4f\n',a,x_opt(1),x_opt(2),x_opt(3),x_opt(4),-fval);
        end
    end
end

figure('Color','w','Position',[100 100 800 600]);
plot(risk_levels,opt_returns,'b.-','LineWidth',1.5,'MarkerSize',10); hold on;
plot(0,r0,'gs','MarkerSize',15,'LineWidth',2,'MarkerFaceColor','g');
key_idx = [1,6,11,16,21]; key_idx(key_idx>length(risk_levels))=[];
for k = key_idx
    plot(risk_levels(k),opt_returns(k),'ro','MarkerSize',8,'MarkerFaceColor','r');
end
valid_start = find(opt_returns>r0,1,'first');
if ~isempty(valid_start)
    plot(risk_levels(valid_start:end),opt_returns(valid_start:end),'r-','LineWidth',2.5);
end
grid on; xlabel('风险','FontSize',14); ylabel('收益率','FontSize',14);
set(gca,'FontSize',12);

fprintf('\n投资建议:\n');
risk_limits = [0.05, 0.10, 0.20];
for t = 1:3
    idx = find(risk_levels<=risk_limits(t),1,'last');
    if ~isempty(idx) && opt_returns(idx)>0
        xr = opt_x(idx,:);
        fprintf('风险≤%.0f%%: 存款%.1f%% S1:%.1f%% S2:%.1f%% S3:%.1f%% 收益:%.2f%%\n', ...
            risk_limits(t)*100,xr(1)*100,xr(2)*100,xr(3)*100,xr(4)*100,opt_returns(idx)*100);
    end
end
