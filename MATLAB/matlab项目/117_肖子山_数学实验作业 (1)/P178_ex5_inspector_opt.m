clear; clc; close all;
fprintf('========== P178 题5 检验员优化 ==========\n\n');

fprintf('遍历:\n');
min_cost = inf; opt_x1 = 0; opt_x2 = 0;
for x1 = 0:20
    for x2 = 0:20
        if 200*x1 + 120*x2 >= 1800
            cost = 400*x1 + 360*x2;
            if cost < min_cost, min_cost = cost; opt_x1 = x1; opt_x2 = x2; end
        end
    end
end
fprintf('  一级:%d  二级:%d  日产量:%d  日成本:%.0f\n\n', opt_x1, opt_x2, 200*opt_x1+120*opt_x2, min_cost);

fprintf('intlinprog:\n');
f = [400; 360]; A = [-200, -120]; b = [-1800];
lb = [0; 0]; intcon = [1, 2];
[x_opt, cost_opt] = intlinprog(f, intcon, A, b, [], [], lb, []);
fprintf('  一级:%d  二级:%d  日产量:%d  日成本:%.0f\n', x_opt(1), x_opt(2), 200*x_opt(1)+120*x_opt(2), cost_opt);

figure('Color','w','Position',[100 100 800 600]);
[X1,X2] = meshgrid(0:15,0:15);
valid = (200*X1+120*X2)>=1800; C = 400*X1+360*X2; C(~valid)=NaN;
imagesc(0:15,0:15,C); colorbar; colormap(jet); hold on;
plot(opt_x1,opt_x2,'rp','MarkerSize',20,'LineWidth',3,'MarkerFaceColor','r');
x1_line = linspace(0,15,100); x2_line = (1800-200*x1_line)/120;
plot(x1_line,x2_line,'w--','LineWidth',2);
set(gca,'YDir','normal','FontSize',12,'XTick',0:15,'YTick',0:15);
xlabel('x_1','FontSize',14); ylabel('x_2','FontSize',14);

fprintf('\n敏感性分析:\n');
fprintf('%-6s %-6s %-10s %-10s %-8s\n','一级','二级','日产量','日成本','可行');
test_pairs = [9,0; 0,15; 6,5; 7,4; 8,2; 9,1; 10,0; 5,7; 4,9; 3,11];
for i = 1:size(test_pairs,1)
    x1_t=test_pairs(i,1); x2_t=test_pairs(i,2);
    prod_t=200*x1_t+120*x2_t; cost_t=400*x1_t+360*x2_t;
    fprintf('%-6d %-6d %-10d %-10.0f %-8s\n',x1_t,x2_t,prod_t,cost_t,string(prod_t>=1800));
end
