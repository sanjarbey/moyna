
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. BOSHLANG'ICH SOZLAMALAR
# ==========================================

np.random.seed(42)

t = np.linspace(0, 120, 1201)  # vaqt, daqiqa

plt.rcParams.update({
    "font.family": "Times New Roman",
    "font.size": 9,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 7,
    "figure.dpi": 140,
    "mathtext.fontset": "stix"
})

# Silliq egri chiziq hosil qilish funksiyasi
def curve(points):
    xp, yp = zip(*points)
    return np.interp(t, xp, yp)

def smooth_noise(scale, window=21):
    noise = np.random.normal(0, scale, len(t))
    kernel = np.ones(window) / window
    return np.convolve(noise, kernel, mode="same")

# ==========================================
# 2. BIRINCHI GRAFIK: C_-0.071
# ==========================================

C_true = curve([
    (0,72), (10,72), (17,71.8), (20,68),
    (23,66.7), (30,66.5), (40,66.6),
    (45,74.5), (48,75.5), (55,76.3),
    (60,76.1), (65,75.7), (72,75.8),
    (78,75.0), (82,67.5), (86,66.8),
    (90,67.3), (96,68.0), (100,67.0),
    (105,72.0), (110,72.8), (120,73.4)
])

C_physical = curve([
    (0,72), (15,71.8), (20,73.0), (25,70.8),
    (35,69.5), (40,68.2), (42,65.8),
    (48,67.0), (55,70.0), (65,71.2),
    (75,72.0), (80,72.0), (82,74.5),
    (87,74.6), (92,72.0), (100,70.0),
    (108,69.0), (115,71.0), (120,71.8)
])

C_hybrid = curve([
    (0,72), (10,72.0), (17,71.7), (25,70.0),
    (35,69.2), (40,68.0), (45,74.2),
    (48,70.5), (55,71.0), (60,74.5),
    (63,71.5), (70,72.0), (75,72.0),
    (80,71.5), (85,71.0), (90,68.0),
    (93,70.0), (100,71.0), (105,72.5),
    (110,71.8), (120,71.6)
])

C_physical += smooth_noise(0.55)
C_hybrid += smooth_noise(0.40)

# ==========================================
# 3. IKKINCHI GRAFIK: TEGIRMON YUKLAMASI
# ==========================================

M_true = curve([
    (0,32), (10,32.5), (17,33.0), (25,34.5),
    (32,35.5), (40,35.5), (45,34.5),
    (52,32.0), (60,30.5), (65,30.2),
    (72,29.5), (78,29.0), (82,29.5),
    (87,31.0), (92,32.5), (100,33.5),
    (108,33.5), (115,33.0), (120,32.5)
])

M_physical = curve([
    (0,32), (15,32.5), (20,31.0), (25,30.0),
    (35,28.0), (40,27.5), (45,28.5),
    (50,29.0), (60,29.2), (65,30.5),
    (72,30.8), (80,32.0), (85,31.0),
    (90,30.0), (100,30.0), (108,31.5),
    (115,32.0), (120,32.0)
])

M_hybrid = curve([
    (0,32), (15,32.5), (20,32.7), (25,32.5),
    (32,31.5), (40,29.5), (45,28.5),
    (50,28.0), (55,28.2), (60,28.5),
    (65,29.0), (72,30.0), (80,31.0),
    (85,31.2), (90,31.0), (100,31.3),
    (108,31.5), (115,31.2), (120,31.0)
])

M_physical += smooth_noise(0.13)
M_hybrid += smooth_noise(0.10)

# ==========================================
# 4. UCHINCHI GRAFIK: XATOLIK NORMASI
# ==========================================

E_physical = curve([
    (0,0.05), (15,0.10), (18,0.30), (25,0.75),
    (32,1.20), (40,1.85), (45,1.65),
    (50,1.60), (60,0.85), (70,0.55),
    (78,0.45), (82,0.60), (86,0.80),
    (90,0.55), (100,0.75), (110,0.60),
    (120,0.30)
])

E_hybrid = curve([
    (0,0.05), (10,0.08), (15,0.10), (20,0.30),
    (25,0.40), (32,0.70), (40,1.45),
    (45,1.60), (50,1.55), (55,1.30),
    (60,0.90), (70,0.60), (78,0.40),
    (82,0.55), (87,0.45), (90,0.20),
    (100,0.45), (110,0.50), (120,0.45)
])

E_physical += smooth_noise(0.060)
E_hybrid += smooth_noise(0.035)

E_physical = np.clip(E_physical, 0, 2)
E_hybrid = np.clip(E_hybrid, 0, 2)

# ==========================================
# 5. GRAFIKLARNI YARATISH
# ==========================================

# O'lcham: width = 13.5 cm, height = 12.7 cm
fig, axes = plt.subplots(
    3, 1,
    figsize=(13.5 / 2.54, 12.7 / 2.54),
    sharex=True,
    gridspec_kw={
        "height_ratios": [1, 1, 1],
        "hspace": 0.12
    }
)

fig.suptitle(
    "Gibrid neyrotarmoqli holat kuzatuvchisining "
    "aniqligi va xatolik konvergentsiyasi",
    fontsize=10,
    fontweight="bold",
    y=0.985
)

# ==========================================
# 6. BIRINCHI GRAFIK
# ==========================================

axes[0].plot(
    t, C_true,
    color="black",
    linewidth=1.6,
    label=r"Haqiqiy qiymat $C_{-0.071}$"
)

axes[0].plot(
    t, C_physical,
    color="red",
    linestyle="--",
    linewidth=1.1,
    label="Yarim empirik fizik kuzatuvchi"
)

axes[0].plot(
    t, C_hybrid,
    color="blue",
    linestyle="-.",
    linewidth=1.1,
    label="Gibrid NT kuzatuvchi"
)

axes[0].set_ylabel(r"$C_{-0.071}$, %")
axes[0].set_ylim(65, 77)
axes[0].set_yticks(np.arange(66, 77, 2))
axes[0].legend(
    loc="upper center",
    ncol=3,
    frameon=True,
    borderpad=0.3,
    handlelength=2
)
axes[0].grid(True, linestyle=":", alpha=0.7)

# ==========================================
# 7. IKKINCHI GRAFIK
# ==========================================

axes[1].plot(
    t, M_true,
    color="black",
    linewidth=1.6,
    label=r"Haqiqiy yuklama $M_m$"
)

axes[1].plot(
    t, M_physical,
    color="red",
    linestyle="--",
    linewidth=1.1,
    label="Fizik kuzatuvchi"
)

axes[1].plot(
    t, M_hybrid,
    color="blue",
    linestyle="-.",
    linewidth=1.1,
    label="Gibrid NT kuzatuvchi"
)

axes[1].set_ylabel(r"$M_m$, t")
axes[1].set_ylim(27, 36.5)
axes[1].set_yticks(np.arange(28, 37, 2))
axes[1].legend(
    loc="upper center",
    ncol=3,
    frameon=True,
    borderpad=0.3,
    handlelength=2
)
axes[1].grid(True, linestyle=":", alpha=0.7)

# ==========================================
# 8. UCHINCHI GRAFIK
# ==========================================

axes[2].plot(
    t, E_physical,
    color="red",
    linestyle="--",
    linewidth=1.2,
    label=r"Fizik kuzatuvchi xatosi $\|e_x\|$"
)

axes[2].plot(
    t, E_hybrid,
    color="blue",
    linewidth=1.2,
    label=r"Gibrid NT kuzatuvchi xatosi $\|e_x\|$"
)

axes[2].set_ylabel(r"$\|e_x(t)\|$")
axes[2].set_xlabel(r"Vaqt $t$, daqiqa")
axes[2].set_ylim(0, 2.0)
axes[2].set_yticks(np.arange(0, 2.1, 0.5))
axes[2].legend(
    loc="upper center",
    ncol=2,
    frameon=True,
    borderpad=0.3,
    handlelength=2
)
axes[2].grid(True, linestyle=":", alpha=0.7)

# ==========================================
# 9. UMUMIY O'QLAR VA VERTIKAL CHIZIQLAR
# ==========================================

for ax in axes:
    ax.set_xlim(0, 120)
    ax.set_xticks(np.arange(0, 121, 20))

    for x in [15, 40, 60, 80, 100]:
        ax.axvline(
            x,
            color="gray",
            linestyle=":",
            linewidth=0.7,
            alpha=0.8
        )

    ax.tick_params(
        axis="both",
        labelsize=8,
        direction="in"
    )

# ==========================================
# 10. JOYLASHUV VA SAQLASH
# ==========================================

fig.subplots_adjust(
    left=0.13,
    right=0.98,
    top=0.92,
    bottom=0.09,
    hspace=0.15
)

# PNG formatida 600 DPI
plt.savefig(
    "gibrid_kuzatuvchi_grafik.png",
    dpi=600,
    bbox_inches=None,
    pad_inches=0
)

# PDF formatida ham saqlash
plt.savefig(
    "gibrid_kuzatuvchi_grafik.pdf",
    format="pdf",
    bbox_inches=None,
    pad_inches=0
)

plt.show()

print("Grafik muvaffaqiyatli yaratildi.")
print("Width: 13.5 cm")
print("Height: 12.7 cm")
print("Resolution: 600 DPI")
