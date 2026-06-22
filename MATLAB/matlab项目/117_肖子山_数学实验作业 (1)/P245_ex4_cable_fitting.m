clear; clc; close all;
fprintf('========== P245 示例4 河底光缆拟合 ==========\n\n');

t = linspace(0,20,21);
P = [9.01,8.96,7.96,7.97,8.02,9.05,10.13,11.18,12.26,13.28,13.32,12.61,11.29,10.22,9.15,7.90,7.95,8.86,9.81,10.80,10.93];

figure('Color','w','Position',[100 100 900 500]);
plot(t,P,'ro','MarkerSize',8,'MarkerFaceColor','r'); hold on; grid on;
xlabel('水平/m','FontSize',14); ylabel('深度/m','FontSize',14);

degrees = [3,5,12,15]; colors = {'b-','g--','m-','c-.'}; x_fit = linspace(0,20,200);
fprintf('SSE:\n');
best_sse = inf; best_p = [];
for i = 1:length(degrees)
    n = degrees(i); p = polyfit(t,P,n); y_fit = polyval(p,x_fit);
    sse = sum((P-polyval(p,t)).^2);
    fprintf('  %d次: %.4f\n',n,sse);
    plot(x_fit,y_fit,colors{i},'LineWidth',2);
    if sse < best_sse, best_sse = sse; best_p = p; end
end
legend('观测点','3次','5次','12次','15次','Location','best','FontSize',11);
set(gca,'FontSize',12);

x_dense = linspace(0,20,1000); y_dense = polyval(best_p,x_dense);
L = sum(sqrt(diff(x_dense).^2 + diff(y_dense).^2));
fprintf('\n弧长: %.4f m\n',L);

figure('Color','w','Position',[100 100 1000 400]);
subplot(1,2,1);
plot(t,P,'ro','MarkerSize',8,'MarkerFaceColor','r'); hold on;
plot(x_fit,polyval(best_p,x_fit),'b-','LineWidth',2); grid on;
xlabel('水平/m','FontSize',12); ylabel('深度/m','FontSize',12);

subplot(1,2,2);
residuals = P - polyval(best_p,t);
bar(t,residuals,'FaceColor',[0.5 0.7 1]); hold on;
plot([0 20],[0 0],'r-','LineWidth',1.5); grid on;
xlabel('水平/m','FontSize',12); ylabel('残差/m','FontSize',12);
