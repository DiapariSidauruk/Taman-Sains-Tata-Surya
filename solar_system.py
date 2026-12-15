"""
TAMAN SAINS TATA SURYA
Grafika Komputer - Proyek Individu
Teknologi: Python, NumPy, Matplotlib (3D)

Jalankan:
    pip install -r requirements.txt
    python solar_system.py

Kontrol:
- Drag mouse pada area 3D: orbit kamera
- Scroll: zoom
- Pause/Resume: jeda atau lanjutkan animasi
- Reset Kamera: mengembalikan sudut pandang awal
- Proyeksi: berganti Perspektif / Ortografis
- Orbit: tampil/sembunyikan lintasan orbit
- Cahaya: berganti mode terang/gelap
- Slider Kecepatan: mengatur kecepatan animasi

Catatan:
Skala ukuran dan periode benda langit disederhanakan untuk kebutuhan visualisasi.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button, Slider

# ----------------------------- KONFIGURASI -----------------------------
FIG_BG = "#070b1b"
AX_BG = "#090f24"
BASE_SPEED = 1.0
FRAME_STEP = 0.035

# Kisi bola untuk visualisasi permukaan
u = np.linspace(0, 2 * np.pi, 26)
v = np.linspace(0, np.pi, 18)
U, V = np.meshgrid(u, v)
UNIT_X = np.cos(U) * np.sin(V)
UNIT_Y = np.sin(U) * np.sin(V)
UNIT_Z = np.cos(V)

def sphere_points(center, radius, spin=0.0):
    """Menghasilkan titik bola; spin memutar pola permukaan pada sumbu lokal Z."""
    lon = U + spin
    x = center[0] + radius * np.cos(lon) * np.sin(V)
    y = center[1] + radius * np.sin(lon) * np.sin(V)
    z = center[2] + radius * np.cos(V)
    return x.ravel(), y.ravel(), z.ravel()

def sphere_colors(kind, spin=0.0):
    """Warna titik bola dengan pola sederhana agar rotasi dapat terlihat."""
    lon = U + spin
    lat = V
    if kind == "earth":
        # Pola daratan sederhana berbasis fungsi periodik, bukan peta geografis.
        land = (np.sin(2.2 * lon) + np.cos(3.1 * lat) +
                0.55 * np.sin(4.0 * lon + 2.0 * lat)) > 0.72
        c = np.empty(U.shape + (4,))
        c[:] = (0.08, 0.38, 0.82, 1.0)
        c[land] = (0.18, 0.66, 0.34, 1.0)
        return c.reshape(-1, 4)
    if kind == "mars":
        return np.tile((0.82, 0.30, 0.16, 1.0), (U.size, 1))
    if kind == "moon":
        shade = 0.58 + 0.18 * np.sin(5 * lon) * np.cos(4 * lat)
        return np.column_stack((shade.ravel(), shade.ravel(), (shade*1.02).ravel(), np.ones(U.size)))
    if kind == "sun":
        glow = 0.88 + 0.12 * np.sin(4 * lon) * np.cos(3 * lat)
        return np.column_stack((np.ones(U.size), (0.55*glow).ravel(), (0.08*glow).ravel(), np.ones(U.size)))
    return np.tile((0.8, 0.8, 0.85, 1.0), (U.size, 1))

def circle_points(radius, z=0.0, n=240):
    t = np.linspace(0, 2*np.pi, n)
    return radius*np.cos(t), radius*np.sin(t), np.full_like(t, z)

# ----------------------------- FIGURE & AXIS -----------------------------
fig = plt.figure(figsize=(13, 9), facecolor=FIG_BG)
ax = fig.add_axes([0.04, 0.20, 0.92, 0.75], projection="3d")
ax.set_facecolor(AX_BG)
ax.set_xlim(-11, 11); ax.set_ylim(-11, 11); ax.set_zlim(-5, 5)
ax.set_box_aspect((1, 1, 0.55))
ax.set_xlabel("Sumbu X", color="white", labelpad=8)
ax.set_ylabel("Sumbu Y", color="white", labelpad=8)
ax.set_zlabel("Sumbu Z", color="white", labelpad=5)
ax.tick_params(colors="#b9c6e4", labelsize=7)
ax.xaxis.pane.set_facecolor((0.04,0.07,0.15,1))
ax.yaxis.pane.set_facecolor((0.04,0.07,0.15,1))
ax.zaxis.pane.set_facecolor((0.04,0.07,0.15,1))
ax.grid(True, alpha=0.18)
ax.view_init(elev=24, azim=-55)
ax.set_proj_type("persp")
fig.suptitle("TAMAN SAINS TATA SURYA  |  VISUALISASI 3D INTERAKTIF",
             color="white", fontsize=15, fontweight="bold", y=0.975)

# Bintang latar
rng = np.random.default_rng(12)
star_x = rng.uniform(-10.5, 10.5, 180)
star_y = rng.uniform(-10.5, 10.5, 180)
star_z = rng.uniform(-4.5, 4.5, 180)
ax.scatter(star_x, star_y, star_z, s=2, c="#9eb6e8", alpha=0.45, depthshade=False)

# Orbit lintasan
orbit_artists = []
for radius, color, width in [(5.0, "#4d78bb", 1.1), (8.5, "#a65d45", 1.0), (10.0, "#8d91a8", 0.8)]:
    ox, oy, oz = circle_points(radius, z=0)
    line, = ax.plot(ox, oy, oz, color=color, lw=width, alpha=0.55, linestyle="--")
    orbit_artists.append(line)
mx, my, mz = circle_points(1.25, z=0.15)
moon_orbit, = ax.plot(mx, my, mz, color="#c7cbd8", lw=0.8, alpha=0.7, linestyle=":")
orbit_artists.append(moon_orbit)

# Object artists: scatter points on spheres
objects = {}
def add_body(name, radius, kind, initial_center=(0,0,0), size=11):
    xyz = sphere_points(initial_center, radius)
    sc = ax.scatter(*xyz, s=size, c=sphere_colors(kind), depthshade=False, linewidths=0)
    objects[name] = {"artist": sc, "radius": radius, "kind": kind}
    return sc

add_body("sun", 1.15, "sun", size=15)
add_body("earth", 0.52, "earth", size=9)
add_body("moon", 0.19, "moon", size=7)
add_body("mars", 0.42, "mars", size=8)
add_body("satellite", 0.10, "satellite", size=10)

# Wahana pengamat: objek majemuk sederhana berupa badan dan dua panel
spacecraft_body = ax.scatter([], [], [], marker="^", s=75, c="#e9e6ff",
                             edgecolors="#6f83c7", linewidths=0.8, depthshade=False)
panel_left = ax.scatter([], [], [], marker="s", s=24, c="#4cc9f0", depthshade=False)
panel_right = ax.scatter([], [], [], marker="s", s=24, c="#4cc9f0", depthshade=False)

# Penanda sumbu rotasi Bumi
earth_axis, = ax.plot([], [], [], color="#e7f3ff", lw=1.4, alpha=0.9)
# Garis skematis hierarki orbit Bulan
earth_label = ax.text(0, 0, 0.8, "BUMI", color="#d7ecff", fontsize=8, ha="center")
moon_label = ax.text(0, 0, 0.4, "BULAN", color="#e6e8ef", fontsize=7, ha="center")

# Label objek statis dan keterangan
ax.text(0, 0, 1.45, "MATAHARI", color="#ffd27a", fontsize=8, ha="center")
status_text = fig.text(0.05, 0.155, "Status: Animasi berjalan | Proyeksi: Perspektif | Orbit: tampil",
                       color="#dce6ff", fontsize=9)
fig.text(0.05, 0.125,
         "Interaksi: drag = orbit kamera  |  scroll = zoom  |  gunakan tombol di bawah",
         color="#9eaccb", fontsize=8)

# ----------------------------- STATE & UPDATE -----------------------------
state = {"t": 0.0, "paused": False, "show_orbits": True,
         "projection": "persp", "light": True, "speed": BASE_SPEED}

def set_scatter(sc, xyz):
    sc._offsets3d = xyz

def update_scene(_frame):
    if not state["paused"]:
        state["t"] += FRAME_STEP * state["speed"]
    t = state["t"]

    # Transformasi revolusi: translasi pusat Bumi/Mars terhadap Matahari.
    earth_angle = 0.55 * t
    earth_center = np.array([5.0*np.cos(earth_angle), 5.0*np.sin(earth_angle), 0.0])

    mars_angle = 0.27 * t + 1.0
    mars_center = np.array([8.5*np.cos(mars_angle), 8.5*np.sin(mars_angle), 0.25])

    # Transformasi hierarki: posisi Bulan dihitung dari pusat Bumi (induk).
    moon_angle = 1.7 * t
    moon_offset = np.array([1.25*np.cos(moon_angle), 1.25*np.sin(moon_angle), 0.15])
    moon_center = earth_center + moon_offset

    # Satelit mengorbit Bumi pada lintasan lebih kecil.
    sat_angle = 2.6 * t
    sat_center = earth_center + np.array([0.72*np.cos(sat_angle), 0.72*np.sin(sat_angle), 0.38])

    # Wahana pengamat bergerak pada lintasan luar.
    craft_angle = 0.18 * t + 2.1
    craft_center = np.array([10.0*np.cos(craft_angle), 10.0*np.sin(craft_angle), 1.0*np.sin(0.5*t)])

    centers = {"sun": np.array([0.,0.,0.]), "earth": earth_center,
               "moon": moon_center, "mars": mars_center, "satellite": sat_center}
    spins = {"sun": 0.10*t, "earth": 1.5*t, "moon": 0.25*t, "mars": 0.9*t, "satellite": 0.0}

    for name, center in centers.items():
        obj = objects[name]
        xyz = sphere_points(center, obj["radius"], spins[name])
        set_scatter(obj["artist"], xyz)
        obj["artist"].set_facecolors(sphere_colors(obj["kind"], spins[name]))

    # Komponen wahana: badan dan dua panel surya (objek majemuk).
    set_scatter(spacecraft_body, ([craft_center[0]], [craft_center[1]], [craft_center[2]]))
    set_scatter(panel_left, ([craft_center[0]-0.22], [craft_center[1]], [craft_center[2]]))
    set_scatter(panel_right, ([craft_center[0]+0.22], [craft_center[1]], [craft_center[2]]))

    # Sumbu rotasi Bumi: dimiringkan sekitar 23 derajat.
    tilt = np.deg2rad(23.0)
    axis_vec = np.array([np.sin(tilt), 0, np.cos(tilt)]) * 0.95
    earth_axis.set_data_3d([earth_center[0]-axis_vec[0], earth_center[0]+axis_vec[0]],
                           [earth_center[1]-axis_vec[1], earth_center[1]+axis_vec[1]],
                           [earth_center[2]-axis_vec[2], earth_center[2]+axis_vec[2]])
    earth_label.set_position((earth_center[0], earth_center[1]))
    earth_label.set_3d_properties(0.72)
    moon_label.set_position((moon_center[0], moon_center[1]))
    moon_label.set_3d_properties(0.34)

    # Dua mode pencahayaan disimulasikan melalui warna latar dan intensitas objek.
    if state["light"]:
        ax.set_facecolor("#090f24")
        fig.patch.set_facecolor(FIG_BG)
    else:
        ax.set_facecolor("#02040b")
        fig.patch.set_facecolor("#02040b")

    status_text.set_text(
        f"Status: {'Dijeda' if state['paused'] else 'Animasi berjalan'} | "
        f"Proyeksi: {'Perspektif' if state['projection']=='persp' else 'Ortografis'} | "
        f"Orbit: {'tampil' if state['show_orbits'] else 'sembunyi'} | "
        f"Kecepatan: {state['speed']:.1f}x"
    )
    return []

ani = FuncAnimation(fig, update_scene, interval=45, blit=False, cache_frame_data=False)

# ----------------------------- KONTROL UI -----------------------------
def toggle_pause(_):
    state["paused"] = not state["paused"]
    pause_button.label.set_text("Resume" if state["paused"] else "Pause")

def reset_camera(_):
    ax.view_init(elev=24, azim=-55)
    ax.set_xlim(-11,11); ax.set_ylim(-11,11); ax.set_zlim(-5,5)

def toggle_projection(_):
    state["projection"] = "ortho" if state["projection"] == "persp" else "persp"
    ax.set_proj_type(state["projection"])
    projection_button.label.set_text("Ke Perspektif" if state["projection"] == "ortho" else "Ke Ortografis")

def toggle_orbits(_):
    state["show_orbits"] = not state["show_orbits"]
    for line in orbit_artists:
        line.set_visible(state["show_orbits"])
    orbit_button.label.set_text("Tampilkan Orbit" if not state["show_orbits"] else "Sembunyikan Orbit")

def toggle_light(_):
    state["light"] = not state["light"]
    light_button.label.set_text("Mode Terang" if not state["light"] else "Mode Gelap")

# Tombol dibuat di area bawah figure.
ax_pause = fig.add_axes([0.08, 0.045, 0.12, 0.05])
ax_reset = fig.add_axes([0.22, 0.045, 0.13, 0.05])
ax_proj = fig.add_axes([0.37, 0.045, 0.15, 0.05])
ax_orbit = fig.add_axes([0.54, 0.045, 0.16, 0.05])
ax_light = fig.add_axes([0.72, 0.045, 0.13, 0.05])

pause_button = Button(ax_pause, "Pause", color="#26365b", hovercolor="#405987")
reset_button = Button(ax_reset, "Reset Kamera", color="#26365b", hovercolor="#405987")
projection_button = Button(ax_proj, "Ke Ortografis", color="#26365b", hovercolor="#405987")
orbit_button = Button(ax_orbit, "Sembunyikan Orbit", color="#26365b", hovercolor="#405987")
light_button = Button(ax_light, "Mode Gelap", color="#26365b", hovercolor="#405987")
for b in [pause_button, reset_button, projection_button, orbit_button, light_button]:
    b.label.set_color("white")
pause_button.on_clicked(toggle_pause)
reset_button.on_clicked(reset_camera)
projection_button.on_clicked(toggle_projection)
orbit_button.on_clicked(toggle_orbits)
light_button.on_clicked(toggle_light)

ax_speed = fig.add_axes([0.30, 0.005, 0.42, 0.025], facecolor="#26365b")
speed_slider = Slider(ax_speed, "Kecepatan", 0.2, 3.0, valinit=BASE_SPEED, valstep=0.1,
                      color="#6b8fd6")
speed_slider.label.set_color("white")
speed_slider.valtext.set_color("white")
def change_speed(value):
    state["speed"] = float(value)
speed_slider.on_changed(change_speed)

plt.show()
