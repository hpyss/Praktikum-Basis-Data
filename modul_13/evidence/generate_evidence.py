"""
Generator Diagram Arsitektur Polyglot Persistence (Monochrome B&W) & Bukti Terminal
Mematuhi standar GEMINI.md: Hitam-Putih (Monochrome) dengan kontras tajam dan latar putih bersih.
"""

import os
import subprocess
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE_DIR, "evidence", "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)


def generate_architecture_diagram():
    fig, ax = plt.subplots(figsize=(10, 5.2), dpi=200)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    # Judul
    ax.text(5, 4.85, "ARSITEKTUR POLYGLOT PERSISTENCE SIMPAK (MODUL 13)",
            ha="center", va="center", fontsize=12, fontweight="bold", color="black", family="serif")
    ax.text(5, 4.55, "Pembagian Tanggung Jawab MySQL (Relasional) dan Redis (Key-Value Store)",
            ha="center", va="center", fontsize=9.5, color="black", family="serif")

    def draw_box(x, y, w, h, title, lines, lw=1.5):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05",
                                      facecolor="white", edgecolor="black", linewidth=lw)
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h - 0.25, title, ha="center", va="center",
                fontsize=9.5, fontweight="bold", color="black", family="serif")
        ax.plot([x + 0.1, x + w - 0.1], [y + h - 0.45, y + h - 0.45], color="black", linewidth=0.8)
        body = "\n".join(lines)
        ax.text(x + 0.15, y + h - 0.6, body, ha="left", va="top",
                fontsize=8, color="black", family="monospace", linespacing=1.4)

    # Box 1: MySQL
    draw_box(0.4, 1.3, 2.7, 2.7, "MySQL 8.4 (Source of Truth)", [
        "- pengguna & peran",
        "- gedung & ruangan",
        "- kategori_aset & aset",
        "- laporan_perbaikan",
        "- detail_biaya_perbaikan",
        "- vendor",
        "",
        "Sifat: Permanen, ACID,",
        "Relasional & Audit Biaya"
    ])

    # Box 2: Pipeline ETL
    draw_box(3.65, 1.75, 2.7, 1.8, "Pipeline Migrasi Parsial", [
        "1. Extract (SQL -> JSON)",
        "   Filter pengguna aktif,",
        "   aset, & status laporan",
        "2. Transform (Rel -> KV)",
        "   Key naming + TTL",
        "3. Load (SET / HSET)"
    ])

    # Box 3: Redis
    draw_box(6.9, 1.3, 2.7, 2.7, "Redis 7.2+ (Key-Value)", [
        "- session:pengguna:<id>",
        "  (String JSON, TTL 1800s)",
        "- cache:aset:<id>",
        "  (Hash, TTL 3600s)",
        "- status:perbaikan:<id>",
        "  (String JSON, TTL 7200s)",
        "- config:simpak:*",
        "",
        "Sifat: Akses O(1) via Key"
    ])

    # Panah
    ax.annotate("", xy=(3.6, 2.65), xytext=(3.15, 2.65),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.5))
    ax.annotate("", xy=(6.85, 2.65), xytext=(6.4, 2.65),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.5))

    # Footer Aplikasi
    rect_app = patches.Rectangle((2.5, 0.25), 5.0, 0.65, facecolor="white", edgecolor="black", linewidth=1.2)
    ax.add_patch(rect_app)
    ax.text(5.0, 0.57, "Aplikasi SIMPAK (Dual-Access: Transaksi ke MySQL | Sesi & Cache ke Redis)",
            ha="center", va="center", fontsize=8.5, fontweight="bold", color="black", family="serif")

    ax.annotate("", xy=(1.75, 1.25), xytext=(3.2, 0.9),
                arrowprops=dict(arrowstyle="<->", color="black", lw=1.2, linestyle="--"))
    ax.annotate("", xy=(8.25, 1.25), xytext=(6.8, 0.9),
                arrowprops=dict(arrowstyle="<->", color="black", lw=1.2, linestyle="--"))

    out_path = os.path.join(OUT_DIR, "01_arsitektur_polyglot_simpak.png")
    plt.tight_layout()
    plt.savefig(out_path, dpi=200, facecolor="white")
    plt.close()
    print(f"[IMG] Saved {out_path}")


def generate_terminal_screenshot(title: str, commands: list, filename: str):
    outputs = []
    for cmd in commands:
        res = subprocess.run(cmd, cwd=BASE_DIR, capture_output=True, text=True, shell=True)
        outputs.append(f"$ {cmd}\n{res.stdout.strip()}")
    full_text = "\n\n".join(outputs)
    lines = full_text.splitlines()

    fig_h = max(4.0, len(lines) * 0.19 + 0.8)
    fig, ax = plt.subplots(figsize=(10.5, fig_h), dpi=160)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(0.01, 0.98, title, transform=ax.transAxes, ha="left", va="top",
            fontsize=10, fontweight="bold", color="black", family="monospace")
    ax.text(0.01, 0.94, "\n".join(lines), transform=ax.transAxes, ha="left", va="top",
            fontsize=8, color="black", family="monospace", linespacing=1.35)

    out_path = os.path.join(OUT_DIR, filename)
    plt.tight_layout()
    plt.savefig(out_path, dpi=160, facecolor="white", bbox_inches="tight")
    plt.close()
    print(f"[IMG] Saved {out_path}")


if __name__ == "__main__":
    generate_architecture_diagram()
    generate_terminal_screenshot(
        "BUKTI EKSEKUSI PIPELINE MIGRASI (EXTRACT -> TRANSFORM -> LOAD)",
        [
            "python migration/extraction/extract_mysql.py",
            "python migration/transformation/transform_to_kv.py",
            "python migration/loading/load_to_redis.py",
        ],
        "02_bukti_migrasi_etl.png",
    )
    generate_terminal_screenshot(
        "BUKTI PENGUJIAN OPERASI CRUD & WORKLOAD KEY-VALUE STORE (REDIS)",
        [
            "python target-dbms/crud/test_crud_redis.py",
            "python target-dbms/workload-query/test_workload_redis.py",
        ],
        "03_bukti_crud_dan_workload.png",
    )
