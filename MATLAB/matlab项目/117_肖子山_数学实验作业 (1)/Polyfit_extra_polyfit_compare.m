clear; clc; close all;
fprintf('========== polyfit附加题 ==========\n\n');

x = [0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0];
y = [-0.447,1.978,3.28,6.16,7.08,7.34,7.66,9.56,9.48,9.3,11.2];
n = length(x);

p3 = polyfit(x,y,3); y3_fit = polyval(p3,x);
e3 = y - y3_fit; SSE3 = sum(e3.^2); RMSE3 = sqrt(SSE3/n); R2_3 = 1-SSE3/sum((y-mean(y)).^2);
fprintf('3次: SSE=%.4f  RMSE=%.4f  R2=%.6f\n',SSE3,RMSE3,R2_3);

p6 = polyfit(x,y,6); y6_fit = polyval(p6,x);
e6 = y - y6_fit; SSE6 = sum(e6.^2); RMSE6 = sqrt(SSE6/n); R2_6 = 1-SSE6/sum((y-mean(y)).^2);
fprintf('6次: SSE=%.4f  RMSE=%.4f  R2=%.6f\n',SSE6,RMSE6,R2_6);

if R2_6>R2_3, fprintf('\n6次拟合更好\n'); else, fprintf('\n3次拟合更好\n'); end

figure('Color','w','Position',[100 100 1200 500]);
subplot(1,2,1); x_plot = linspace(0,1,200);
plot(x,y,'ro','MarkerSize',10,'MarkerFaceColor','r'); hold on;
plot(x_plot,polyval(p3,x_plot),'b-','LineWidth',2);
plot(x_plot,polyval(p6,x_plot),'g--','LineWidth',2);
grid on; xlabel('x','FontSize',14); ylabel('y','FontSize',14);
set(gca,'FontSize',12);

subplot(1,2,2); bw = 0.03; x_bar = 1:n;
bar(x_bar-bw/2,e3,bw,'FaceColor',[0.3 0.6 1]); hold on;
bar(x_bar+bw/2,e6,bw,'FaceColor',[1 0.6 0.3]);
plot([0 n+1],[0 0],'k-','LineWidth',1);
set(gca,'XTick',x_bar,'XTickLabel',split(num2str(x,'%.1f ')));
xlabel('数据点','FontSize',14); ylabel('残差','FontSize',14);
grid on; set(gca,'FontSize',12);
