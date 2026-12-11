
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

# =====================================================
# 1. BOSHLANG'ICH SOZLAMALAR
# =====================================================

np.random.seed(42)

t = np.linspace(0, 120, 1201)

plt.rcParams.update({
    "font.family": "Times New Roman",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "legend.fontsize": 7,
    "figure.dpi": 140,
    "mathtext.fontset": "stix"
})

def curve(points):
    xp, yp = zip(*points)
    return np.interp(t, xp, yp)

def smooth_noise(scale, window=15):
    noise = np.random.normal(0, scale, len(t))
    kernel = np.ones(window) / window
    return np.convolve(noise, kernel, mode="same")

# =====================================================
# 2. BIRINCHI GRAFIK: GRANULOMETRIK TARKIB C_-0.071
# =====================================================

C_target = 72.0

C_pid = curve([
    (0,72), (10,72.2), (15,71.8),
    (20,68.0), (25,66.5), (35,64.5),
    (40,63.5), (42,70.5), (45,72.0),
    (55,73.5), (65,75.5), (70,76.0),
    (78,75.8), (80,75.5), (85,68.0),
    (90,67.5), (95,68.0), (100,67.0),
    (105,72.0), (110,73.0), (120,73.2)
])

C_empirical = curve([
    (0,72), (10,72.3), (15,72.0),
    (20,67.0), (25,65.5), (30,65.0),
    (40,65.2), (42,71.0), (45,75.5),
    (50,77.0), (55,77.2), (60,76.5),
    (65,75.5), (70,74.5), (78,74.5),
    (80,75.0), (85,66.5), (90,66.0),
    (95,65.5), (100,64.5), (105,71.5),
    (110,73.5), (120,74.5)
])

C_neural = curve([
    (0,72), (10,72.2), (15,71.8),
    (20,67.5), (25,67.0), (35,67.5),
    (40,67.8), (42,73.5), (45,76.0),
    (50,76.3), (55,76.0), (60,75.8),
    (65,75.5), (70,75.8), (78,75.2),
    (80,75.5), (85,67.5), (90,67.0),
    (95,68.0), (100,67.5), (105,73.5),
    (110,73.0), (120,73.3)
])

C_mpc = curve([
    (0,72), (10,72.1), (15,71.8),
    (20,67.8), (25,67.0), (35,66.8),
    (40,67.0), (42,73.0), (45,75.5),
    (50,76.0), (55,76.2), (60,75.7),
    (65,75.5), (70,75.8), (78,75.0),
    (80,75.2), (85,67.0), (90,67.0),
    (95,68.0), (100,67.0), (105,72.5),
    (110,73.0), (120,73.3)
])

C_pid += smooth_noise(0.15)
C_empirical += smooth_noise(0.20)
C_neural += smooth_noise(0.16)
C_mpc += smooth_noise(0.10)

# =====================================================
# 3. IKKINCHI GRAFIK: TEGIRMON YUKLAMASI M_m
# =====================================================

M_limit = 36.5

M_pid = curve([
    (0,32), (10,32.0), (15,32.5),
    (20,34.0), (30,37.0), (40,39.5),
    (45,39.8), (50,37.5), (60,35.0),
    (70,32.0), (80,30.0), (85,31.0),
    (90,33.0), (100,34.5), (105,35.0),
    (110,34.0), (120,33.0)
])

M_empirical = curve([
    (0,32), (10,32.0), (15,32.0),
    (20,34.0), (30,37.0), (40,38.0),
    (45,34.0), (50,31.0), (60,27.5),
    (65,27.2), (70,28.0), (80,29.0),
    (85,30.5), (90,33.0), (100,38.0),
    (105,37.0), (110,34.0), (120,31.0)
])

M_neural = curve([
    (0,32), (10,32.0), (15,32.5),
    (20,33.0), (30,34.5), (40,36.0),
    (45,34.0), (50,32.0), (60,30.0),
    (65,30.5), (70,29.5), (80,29.0),
    (85,30.0), (90,32.0), (100,33.5),
    (105,33.5), (110,33.0), (120,32.5)
])

M_mpc = curve([
    (0,32), (10,32.0), (15,32.5),
    (20,33.0), (30,35.0), (40,36.0),
    (45,34.0), (50,32.0), (60,30.5),
    (65,30.0), (70,29.5), (80,29.2),
    (85,30.0), (90,32.0), (100,33.5),
    (105,33.5), (110,33.0), (120,32.5)
])

M_pid += smooth_noise(0.08)
M_empirical += smooth_noise(0.10)
M_neural += smooth_noise(0.10)
M_mpc += smooth_noise(0.07)

# =====================================================
# 4. UCHINCHI GRAFIK: RUDA BERISH UNUMDORLIGI
# =====================================================

Q_nominal = 110.0

Q_pid = curve([
    (0,110), (10,110), (15,110),
    (20,110), (25,110), (30,110),
    (40,110), (45,110), (55,110),
    (65,110), (75,110), (80,110),
    (85,110), (90,110), (100,110),
    (110,110), (120,110)
])

Q_empirical = curve([
    (0,110), (10,108), (15,112),
    (20,116), (25,115), (30,105),
    (35,92), (40,85), (45,87),
    (50,90), (55,95), (60,100),
    (65,110), (70,125), (75,128),
    (80,130), (85,127), (90,120),
    (95,110), (100,105), (105,87),
    (110,89), (115,93), (120,96)
])

Q_neural = curve([
    (0,110), (5,125), (10,115),
    (15,120), (20,105), (25,100),
    (30,98), (35,98), (40,98),
    (45,115), (50,105), (55,110),
    (60,112), (62,130), (65,115),
    (70,114), (75,130), (80,120),
    (85,115), (90,98), (95,105),
    (100,110), (105,120), (110,110),
    (115,112), (120,112)
])

Q_mpc = curve([
    (0,110), (5,105), (10,108),
    (15,110), (20,112), (25,108),
    (30,98), (35,98), (40,98),
    (45,105), (50,108), (55,110),
    (60,115), (65,110), (70,115),
    (75,118), (80,112), (85,115),
    (90,98), (95,105), (100,107),
    (105,110), (110,112), (115,111),
    (120,113)
])

Q_pid += smooth_noise(0.15)
Q_empirical += smooth_noise(1.0)
Q_neural += smooth_noise(1.5)
Q_mpc += smooth_noise(0.9)

# =====================================================
# 5. CHIZIQLAR USLUBI
# =====================================================

styles = {
    "pid": {
        "color": "red",
        "linestyle": "--",
        "linewidth": 1.1
    },
    "empirical": {
        "color": "#E58A20",
        "linestyle": "-.",
        "linewidth": 1.1
    },
    "neural": {
        "color": "steelblue",
        "linestyle": ":",
        "linewidth": 1.4
    },
    "mpc": {
        "color": "green",
        "linestyle": "-",
        "linewidth": 1.5
    }
}

# =====================================================
# 6. FIGURA VA UCHTA GRAFIK
# =====================================================

fig, axes = plt.subplots(
    3, 1,
    figsize=(13.5 / 2.54, 12.7 / 2.54),
    sharex=True
)

fig.suptitle(
    "To‘rtta boshqaruv arxitekturasining o‘tish jarayonlari qiyosiy tahlili",
    fontsize=10,
    fontweight="bold",
    y=0.985
)

# =====================================================
# 7. BIRINCHI GRAFIK: C_-0.071
# =====================================================

axes[0].plot(t, C_pid, **styles["pid"])
axes[0].plot(t, C_empirical, **styles["empirical"])
axes[0].plot(t, C_neural, **styles["neural"])
axes[0].plot(t, C_mpc, **styles["mpc"])

axes[0].axhline(
    C_target,
    color="black",
    linewidth=0.8,
    linestyle="-"
)

axes[0].set_ylabel(r"$C_{-0.071}$, %")
axes[0].set_ylim(62.5, 78)
axes[0].set_yticks(np.arange(65, 78, 2.5))
axes[0].grid(True, linestyle=":", alpha=0.5)

# =====================================================
# 8. IKKINCHI GRAFIK: M_m
# =====================================================

axes[1].plot(t, M_pid, **styles["pid"])
axes[1].plot(t, M_empirical, **styles["empirical"])
axes[1].plot(t, M_neural, **styles["neural"])
axes[1].plot(t, M_mpc, **styles["mpc"])

axes[1].axhline(
    M_limit,
    color="brown",
    linestyle=":",
    linewidth=1.2
)

axes[1].set_ylabel(r"$M_m$, t")
axes[1].set_ylim(26.5, 40.5)
axes[1].set_yticks(np.arange(28, 41, 2))
axes[1].grid(True, linestyle=":", alpha=0.5)

# =====================================================
# 9. UCHINCHI GRAFIK: Q_ore
# =====================================================

axes[2].plot(t, Q_pid, **styles["pid"])
axes[2].plot(t, Q_empirical, **styles["empirical"])
axes[2].plot(t, Q_neural, **styles["neural"])
axes[2].plot(t, Q_mpc, **styles["mpc"])

axes[2].axhline(
    Q_nominal,
    color="black",
    linestyle="--",
    linewidth=0.8
)

axes[2].set_ylabel(r"$Q_{ore}$, t/soat")
axes[2].set_xlabel(r"Vaqt $t$, daqiqa")
axes[2].set_ylim(80, 133)
axes[2].set_yticks(np.arange(90, 131, 10))
axes[2].grid(True, linestyle=":", alpha=0.5)

# =====================================================
# 10. UMUMIY VAQT O'QI VA VERTIKAL CHIZIQLAR
# =====================================================

for ax in axes:
    ax.set_xlim(0, 120)
    ax.set_xticks(np.arange(0, 121, 20))

    for x in [15, 40, 60, 80, 100]:
        ax.axvline(
            x,
            color="gray",
            linestyle=":",
            linewidth=0.65,
            alpha=0.8
        )

    ax.tick_params(
        axis="both",
        labelsize=8,
        direction="in"
    )

# =====================================================
# 11. UMUMIY LEGENDA — FAQAT BIR MARTA
# =====================================================

legend_items = [
    Line2D(
        [0], [0],
        color="red",
        linestyle="--",
        linewidth=1.2,
        label="1) An'anaviy PID"
    ),
    Line2D(
        [0], [0],
        color="#E58A20",
        linestyle="-.",
        linewidth=1.2,
        label="2) Empirik korreksiyali PID"
    ),
    Line2D(
        [0], [0],
        color="steelblue",
        linestyle=":",
        linewidth=1.5,
        label="3) PID + Gibrid NT kuzatuvchi"
    ),
    Line2D(
        [0], [0],
        color="green",
        linestyle="-",
        linewidth=1.6,
        label="4) Uch darajali: PID + NT + MPC"
    ),
    Line2D(
        [0], [0],
        color="black",
        linestyle="-",
        linewidth=0.9,
        label="Topshiriq (72%)"
    ),
    Line2D(
        [0], [0],
        color="brown",
        linestyle=":",
        linewidth=1.2,
        label="Yuklama chegarasi (36.5 t)"
    ),
    Line2D(
        [0], [0],
        color="black",
        linestyle="--",
        linewidth=0.9,
        label="Nominal unumdorlik"
    )
]

# Legenda barcha grafiklardan yuqorida, bir marta
fig.legend(
    handles=legend_items,
    loc="upper center",
    bbox_to_anchor=(0.52, 0.945),
    ncol=2,
    frameon=True,
    framealpha=0.95,
    fontsize=6.5,
    borderpad=0.45,
    labelspacing=0.35,
    handlelength=2.2,
    columnspacing=1.0
)

# =====================================================
# 12. JOYLASHUV VA SAQLASH
# =====================================================

fig.subplots_adjust(
    left=0.13,
    right=0.98,
    top=0.76,
    bottom=0.10,
    hspace=0.20
)

# PNG formatida saqlash
plt.savefig(
    "tortta_boshqaruv_arxitekturasi.png",
    dpi=600,
    bbox_inches=None,
    pad_inches=0
)

# PDF formatida saqlash
plt.savefig(
    "tortta_boshqaruv_arxitekturasi.pdf",
    format="pdf",
    bbox_inches=None,
    pad_inches=0
)

plt.show()

print("Grafik muvaffaqiyatli yaratildi.")
print("O'lcham: 13.5 x 12.7 cm")
print("Sifat: 600 DPI")
print("Umumiy legenda: 1 marta, grafiklardan yuqorida")
print("Formatlar: PNG va PDF")
