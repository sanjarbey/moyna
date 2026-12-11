
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. BOSHLANG'ICH SOZLAMALAR
# ==========================================

plt.rcParams.update({
    "font.family": "Times New Roman",
    "font.size": 9,
    "axes.titlesize": 11,
    "axes.labelsize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "figure.dpi": 140,
    "mathtext.fontset": "stix"
})

# Boshqaruv arxitekturalari
labels = [
    "PID",
    "Empirik\nPID",
    "PID +\nNT-kuz.",
    "PID+NT\n+MPC"
]

colors = [
    "#d62728",  # qizil
    "#ff7f0e",  # to'q sariq
    "#1f77b4",  # ko'k
    "#2ca02c"   # yashil
]

x = np.arange(len(labels))

# ==========================================
# 2. SONLI NATIJALAR
# ==========================================

# 1-grafik: Granulometrik xatolik
RMSE_C = [3.77, 4.35, 3.30, 3.59]

# 2-grafik: Solishtirma energiya
E_kWh = [9.34, 9.80, 10.30, 9.53]

# 3-grafik: O'rtacha unumdorlik
Q_avg = [110.0, 106.0, 104.1, 110.3]

# ==========================================
# 3. UCHTA GRAFIKNI YARATISH
# ==========================================

fig, axes = plt.subplots(
    1, 3,
    figsize=(13.5 / 2.54, 4.2 / 2.54)
)

# ==========================================
# 4. BIRINCHI GRAFIK: RMSE
# ==========================================

bars1 = axes[0].bar(
    x,
    RMSE_C,
    color=colors,
    edgecolor="black",
    linewidth=0.6,
    width=0.58
)

axes[0].set_title(
    "Granulometrik xatolik",
    fontweight="bold",
    pad=8
)

axes[0].set_ylabel(r"$RMSE_C$, %")
axes[0].set_xticks(x)
axes[0].set_xticklabels(labels)
axes[0].set_ylim(0, 5.4)
axes[0].set_yticks(np.arange(0, 6, 1))

# Ustun qiymatlarini yozish
for bar, value in zip(bars1, RMSE_C):
    axes[0].text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.10,
        f"{value:.2f}",
        ha="center",
        va="bottom",
        fontsize=8,
        fontweight="bold"
    )

# ==========================================
# 5. IKKINCHI GRAFIK: ENERGIYA
# ==========================================

bars2 = axes[1].bar(
    x,
    E_kWh,
    color=colors,
    edgecolor="black",
    linewidth=0.6,
    width=0.58
)

axes[1].set_title(
    "Solishtirma energiya",
    fontweight="bold",
    pad=8
)

axes[1].set_ylabel(r"$E_{kWh/t}$, kVt·soat/t")
axes[1].set_xticks(x)
axes[1].set_xticklabels(labels)
axes[1].set_ylim(0, 12.8)
axes[1].set_yticks(np.arange(0, 13, 2))

for bar, value in zip(bars2, E_kWh):
    axes[1].text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.15,
        f"{value:.2f}",
        ha="center",
        va="bottom",
        fontsize=8,
        fontweight="bold"
    )

# ==========================================
# 6. UCHINCHI GRAFIK: UNUMDORLIK
# ==========================================

bars3 = axes[2].bar(
    x,
    Q_avg,
    color=colors,
    edgecolor="black",
    linewidth=0.6,
    width=0.58
)

axes[2].set_title(
    "O‘rtacha unumdorlik",
    fontweight="bold",
    pad=8
)

axes[2].set_ylabel(r"$Q_{ore,avg}$, t/soat")
axes[2].set_xticks(x)
axes[2].set_xticklabels(labels)
axes[2].set_ylim(0, 137)
axes[2].set_yticks(np.arange(0, 131, 20))

for bar, value in zip(bars3, Q_avg):
    axes[2].text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 2,
        f"{value:.1f}",
        ha="center",
        va="bottom",
        fontsize=8,
        fontweight="bold"
    )

# ==========================================
# 7. UMUMIY FORMATLASH
# ==========================================

for ax in axes:
    ax.tick_params(
        axis="both",
        direction="out",
        length=3,
        width=0.8
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.spines["left"].set_linewidth(0.8)
    ax.spines["bottom"].set_linewidth(0.8)

    ax.set_axisbelow(True)

# Grafiklar orasidagi masofa
plt.subplots_adjust(
    left=0.065,
    right=0.99,
    top=0.84,
    bottom=0.22,
    wspace=0.38
)

# ==========================================
# 8. RASMNI SAQLASH
# ==========================================

plt.savefig(
    "boshqaruv_arxitekturalari_samaradorligi.png",
    dpi=600,
    bbox_inches="tight",
    pad_inches=0.04
)

plt.savefig(
    "boshqaruv_arxitekturalari_samaradorligi.pdf",
    format="pdf",
    bbox_inches="tight",
    pad_inches=0.04
)

plt.show()

print("Diagramma yaratildi.")
print("Format: PNG va PDF")
print("Sifat: 600 DPI")
