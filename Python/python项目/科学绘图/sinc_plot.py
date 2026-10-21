# -*- coding: utf-8 -*-
"""sinc 函数可视化：归一化 sinc / sinc^2、旁瓣 dB、sinc 插值重建"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

# 中文字体
cjk = [f.name for f in font_manager.fontManager.ttflist if "CJK" in f.name]
plt.rcParams["font.sans-serif"] = (cjk or ["DejaVu Sans"]) + ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

fig = plt.figure(figsize=(12.5, 9.2), dpi=150)
gs = fig.add_gridspec(2, 2, height_ratios=[1, 0.92], hspace=0.32, wspace=0.22)

# ---------- 1) sinc 与 sinc^2 ----------
ax = fig.add_subplot(gs[0, 0])
x = np.linspace(-4, 4, 4000)
s = np.sinc(x)                      # 归一化: sin(pi x)/(pi x)
ax.plot(x, s, lw=2.0, color="#1f77b4", label=r"$\mathrm{sinc}(x)=\sin(\pi x)/(\pi x)$")
ax.plot(x, s**2, lw=1.8, color="#d62728", alpha=0.85, label=r"$\mathrm{sinc}^2(x)$")
ax.axhline(0, color="k", lw=0.8)
zeros = np.arange(-4, 5)
ax.plot(zeros, np.zeros_like(zeros), "o", ms=5, mfc="white", mec="k", zorder=5)
for k in (-3, -2, -1, 1, 2, 3):
    ax.annotate(f"{k}", (k, 0), textcoords="offset points", xytext=(0, -16),
                ha="center", fontsize=9, color="#444")
ax.annotate("主瓣 峰值 1\n(0, 1)", (0, 1), textcoords="offset points", xytext=(28, -4),
            fontsize=10, arrowprops=dict(arrowstyle="->", lw=1))
ax.set_title("① 两种形状：sinc 与 sinc²（零点都在整数上）", fontsize=12)
ax.set_xlabel("x（归一化，单位=采样间隔）")
ax.set_ylabel("幅度")
ax.set_ylim(-0.45, 1.22)
ax.grid(alpha=0.3)
ax.legend(loc="upper right", fontsize=9, framealpha=0.95)

# ---------- 2) 旁瓣 dB ----------
ax2 = fig.add_subplot(gs[0, 1])
xd = np.linspace(-6, 6, 8000)
xd = xd[np.abs(xd) > 1e-3]
with np.errstate(divide="ignore"):
    db = 20 * np.log10(np.abs(np.sinc(xd)) + 1e-12)
ax2.plot(xd, db, lw=1.4, color="#1f77b4", label=r"$20\log_{10}|\mathrm{sinc}(x)|$")
env = -20 * np.log10(np.pi * np.abs(xd))          # 包络 1/(pi|x|)
ax2.plot(xd, env, "--", lw=1.2, color="#7f7f7f", label="包络 $-20\\log_{10}(\\pi|x|)$（−20 dB/dec）")
ax2.axhline(-13.26, ls=":", lw=1.4, color="#d62728")
ax2.plot([1.4303], [-13.26], "v", color="#d62728", ms=8)
ax2.annotate("第一旁瓣 ≈ −13.26 dB\nx ≈ 1.4303", (1.4303, -13.26),
             textcoords="offset points", xytext=(34, -8), fontsize=10, color="#d62728",
             arrowprops=dict(arrowstyle="->", color="#d62728", lw=1))
ax2.set_title("② 旁瓣衰减：−13.26 dB 起，按 −20 dB/decade 滚降", fontsize=12)
ax2.set_xlabel("x")
ax2.set_ylabel("幅度 (dB)")
ax2.set_ylim(-62, 6)
ax2.set_xlim(-6.2, 6.2)
ax2.grid(alpha=0.3)
ax2.legend(loc="lower right", fontsize=9, framealpha=0.95)
ax2.text(-5.9, 1.5, "主瓣", fontsize=9, color="#555")

# ---------- 3) sinc 插值重建 ----------
ax3 = fig.add_subplot(gs[1, :])
fs = 4.0                      # 采样率 4 Hz → Nyquist 2 Hz
T = 1.0 / fs
f1, f2 = 0.7, 1.6             # 两个分量都 < 2 Hz，带限信号
sig = lambda t: 0.8 * np.sin(2 * np.pi * f1 * t) + 0.4 * np.cos(2 * np.pi * f2 * t)

t = np.linspace(-2.6, 2.6, 5000)
n = np.arange(-200, 201)            # 多取样本，避免两端截断误差
tn, xn = n * T, sig(n * T)
recon = np.sum(xn[:, None] * np.sinc((t[None, :] - tn[:, None]) / T), axis=0)

ax3.plot(t, sig(t), lw=4.5, color="#1f77b4", alpha=0.22, label="原始带限信号 $x(t)$")
ax3.plot(t, recon, lw=1.6, color="#d62728", label="sinc 插值重建 $\\sum_n x(nT)\\,\\mathrm{sinc}\\!\\left(\\frac{t-nT}{T}\\right)$")
vis = np.abs(tn) <= 2.7
ax3.plot(tn[vis], xn[vis], "o", ms=6, mfc="white", mec="k", mew=1.4, zorder=5,
         label="采样点 $x(nT)$（窗口外另有 ±50 s 的样本共同参与重建）")
ax3.set_title(f"③ 采样定理：$f_s$ = {fs:g} Hz，Nyquist = {fs/2:g} Hz，信号最高频率 = {f2:g} Hz < {fs/2:g} Hz ⇒ 每个 sinc 的零点正好落在其他采样点上，样本之间互不干扰，重建与原始曲线重合",
              fontsize=11.5)
ax3.set_xlabel("时间 t (s)")
ax3.set_ylabel("幅度")
ax3.grid(alpha=0.3)
ax3.legend(loc="upper right", fontsize=10, ncol=1, framealpha=0.95)
ax3.set_ylim(-1.45, 1.75)
ax3.set_xlim(-2.75, 2.75)

fig.suptitle("sinc 函数：形状、旁瓣、以及它为什么是理想的插值核", fontsize=15, y=0.975)

out = "/sdcard/Download/DSHA/sinc_plot.png"
fig.savefig(out, bbox_inches="tight", facecolor="white")
print("saved:", out)
print("重建误差 max|recon-x| =", float(np.max(np.abs(recon - sig(t)))))
