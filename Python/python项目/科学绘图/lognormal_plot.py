#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""对数正态分布 LN(mu, sigma^2) 的密度函数与分布函数图。

来源：设 X ~ N(mu, sigma^2)，Y = e^X，则
    f_Y(y) = 1/(sqrt(2pi) sigma y) * exp(-(ln y - mu)^2 / (2 sigma^2)),  y > 0
    F_Y(y) = Phi((ln y - mu)/sigma)
"""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

# --- 中文字体自动挑选 ---
_avail = {f.name for f in font_manager.fontManager.ttflist}
for _c in ["Noto Sans CJK SC", "Noto Sans CJK JP", "Noto Serif CJK SC",
           "WenQuanYi Zen Hei", "Source Han Sans SC", "DejaVu Sans"]:
    if _c in _avail:
        plt.rcParams["font.sans-serif"] = [_c]
        break
plt.rcParams["axes.unicode_minus"] = False

SQRT2PI = math.sqrt(2.0 * math.pi)
def phi(t):            # 标准正态密度
    return math.exp(-0.5 * t * t) / SQRT2PI
def Phi(t):            # 标准正态分布函数
    return 0.5 * (1.0 + math.erf(t / math.sqrt(2.0)))
def lognorm_pdf(y, mu, sigma):
    if y <= 0: return 0.0
    return math.exp(-((math.log(y) - mu) ** 2) / (2 * sigma ** 2)) / (SQRT2PI * sigma * y)
def lognorm_cdf(y, mu, sigma):
    if y <= 0: return 0.0
    return Phi((math.log(y) - mu) / sigma)

MU = 0.0
SIGMAS = [0.25, 0.5, 1.0]
COLORS = ["#1f77b4", "#d62728", "#2ca02c"]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 5.0), dpi=150)

# ================= (a) 密度函数 =================
for s, c in zip(SIGMAS, COLORS):
    xs = [i * 0.005 for i in range(1, 1201)]          # 0.005 .. 6.0
    ys = [lognorm_pdf(x, MU, s) for x in xs]
    ax1.plot(xs, ys, color=c, lw=2.0, label=f"$\\sigma={s}$")

ax1.axvline(math.exp(MU), color="gray", ls=":", lw=1.4)
ax1.text(math.exp(MU) + 0.06, 1.74,
         "中位数 $e^{\\mu}=1$", color="gray", fontsize=9, va="top")

# 均值与众数（以 sigma=1 为例）
s = 1.0
mode = math.exp(MU - s * s)
mean = math.exp(MU + s * s / 2)
ax1.plot([mean], [lognorm_pdf(mean, MU, s)], "o", color=COLORS[2], ms=6, zorder=5)
ax1.annotate(f"均值 $e^{{\\mu+\\sigma^2/2}}={mean:.2f}$",
             xy=(mean, lognorm_pdf(mean, MU, s)), xytext=(mean + 0.55, 0.62),
             color=COLORS[2], fontsize=9,
             arrowprops=dict(arrowstyle="->", color=COLORS[2], lw=1.1))
ax1.annotate(f"众数 $e^{{\\mu-\\sigma^2}}={mode:.2f}$",
             xy=(mode, lognorm_pdf(mode, MU, s)), xytext=(0.06, 1.28),
             color=COLORS[2], fontsize=9,
             arrowprops=dict(arrowstyle="->", color=COLORS[2], lw=1.1))

ax1.set_title("(a) 对数正态分布密度 $f_Y(y)$（$\\mu=0$）", fontsize=12)
ax1.set_xlabel("$y$"); ax1.set_ylabel("$f_Y(y)$")
ax1.set_xlim(0, 4); ax1.set_ylim(0, 1.80)
ax1.grid(alpha=0.3); ax1.legend(fontsize=10, title="参数")

# ================= (b) 分布函数 =================
for s, c in zip(SIGMAS, COLORS):
    xs = [i * 0.005 for i in range(1, 1201)]
    ys = [lognorm_cdf(x, MU, s) for x in xs]
    ax2.plot(xs, ys, color=c, lw=2.0, label=f"$\\sigma={s}$")

ax2.axhline(0.5, color="gray", ls=":", lw=1.4)
ax2.axvline(math.exp(MU), color="gray", ls=":", lw=1.4)
ax2.plot([1.0], [0.5], "o", color="gray", ms=5, zorder=5)
ax2.text(1.06, 0.44, "$F_Y(1)=0.5$（中位数）", color="gray", fontsize=9)
ax2.set_title("(b) 对数正态分布函数 $F_Y(y)$", fontsize=12)
ax2.set_xlabel("$y$"); ax2.set_ylabel("$F_Y(y)$")
ax2.set_xlim(0, 4); ax2.set_ylim(0, 1.02)
ax2.grid(alpha=0.3); ax2.legend(fontsize=10, loc="lower right", title="参数")

fig.suptitle("对数正态分布 $Y=e^{X},\\; X\\sim N(\\mu,\\sigma^2)$"
             "（右偏、非负、$y>0$ 才有密度）", fontsize=13.5, y=0.99)
fig.tight_layout(rect=[0, 0, 1, 0.95])
fig.savefig("/sdcard/Download/DSHA/lognormal-distribution.png",
            bbox_inches="tight", facecolor="white")
print("saved: lognormal-distribution.png")
