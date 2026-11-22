import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, axes = plt.subplots(1, 2, figsize=(14, 8), facecolor='white')

axes[0].set_title('Rencana 1: Query Tree Standar (Tanpa Optimisasi Pushdown)', fontsize=12, fontweight='bold', pad=15)
axes[1].set_title('Rencana 2: Query Tree Teroptimisasi (Selection Pushdown)', fontsize=12, fontweight='bold', pad=15)

for ax in axes:
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')

def draw_node(ax, x, y, text, is_leaf=False, w=4.4, h=0.9):
    box = patches.FancyBboxPatch((x - w/2, y - h/2), w, h,
                                boxstyle='square,pad=0',
                                facecolor='white',
                                edgecolor='black',
                                linewidth=1.5)
    ax.add_patch(box)
    weight = 'bold' if is_leaf else 'normal'
    ax.text(x, y, text, ha='center', va='center', fontsize=9.5, fontweight=weight, color='black')

def draw_line(ax, x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color='black', linewidth=1.5)

# --- Rencana 1 (Kiri) ---
# Root
draw_node(axes[0], 5, 8.5, 'π trip_id, started_at, route_name')
draw_line(axes[0], 5, 8.05, 5, 6.95)

# Node 2: Seleksi
draw_node(axes[0], 5, 6.5, 'σ route_id=12 ∧ started_at >= \'2026-11-01\'', w=5.2)
draw_line(axes[0], 5, 6.05, 5, 4.95)

# Node 3: Join
draw_node(axes[0], 5, 4.5, '⋈ TRIPS.route_id = ROUTES.route_id', w=4.8)
draw_line(axes[0], 5, 4.05, 2.7, 2.75)
draw_line(axes[0], 5, 4.05, 7.3, 2.75)

# Leaves
draw_node(axes[0], 2.7, 2.25, 'TRIPS (Relasi Awal)\n[20.000 tuple / 400 page]', is_leaf=True, w=3.6, h=1.0)
draw_node(axes[0], 7.3, 2.25, 'ROUTES (Relasi Master)\n[100 tuple / 5 page]', is_leaf=True, w=3.6, h=1.0)

# --- Rencana 2 (Kanan) ---
# Root
draw_node(axes[1], 5, 8.5, 'π trip_id, started_at, route_name')
draw_line(axes[1], 5, 8.05, 5, 6.95)

# Node 2: Join
draw_node(axes[1], 5, 6.5, '⋈ TRIPS.route_id = ROUTES.route_id', w=4.8)
draw_line(axes[1], 5, 6.05, 2.7, 4.95)
draw_line(axes[1], 5, 6.05, 7.3, 2.75)

# Node Cabang Kiri: Seleksi Diturunkan (Pushdown)
draw_node(axes[1], 2.7, 4.5, 'σ route_id=12 ∧ started_at >= ...', w=4.4)
draw_line(axes[1], 2.7, 4.05, 2.7, 2.75)

# Leaves
draw_node(axes[1], 2.7, 2.25, 'TRIPS (Relasi Awal)\n[Saring dahulu -> 1.000 tuple]', is_leaf=True, w=3.6, h=1.0)
draw_node(axes[1], 7.3, 2.25, 'ROUTES (Relasi Master)\n[100 tuple / 5 page]', is_leaf=True, w=3.6, h=1.0)

plt.tight_layout()
plt.savefig('praktikum/praktik-basis-data/db_simpak/modul_12/diagram/query_tree.png', dpi=300, facecolor='white')
print('Diagram Query Tree B&W tersimpan dengan sukses di modul_12/diagram/query_tree.png')
