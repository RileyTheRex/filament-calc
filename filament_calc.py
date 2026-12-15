"""Filament Calc - will this print fit on my spools, and what does it cost?

Black & gold tkinter UI. Per color: grams the slicer says + grams left on spool.
Run:  python filament_calc.py
"""
import math
import tkinter as tk
from tkinter import ttk

BG, PANEL, GOLD, DIM, RED, GREEN = "#0b0b0b", "#1a1a1a", "#d4af37", "#8a7424", "#e05555", "#6fcf6f"
FONT = ("Segoe UI", 11)
DENSITY = {"PETG": 1.27, "PLA": 1.24, "ABS": 1.04, "TPU": 1.21}  # g/cm^3
DIAMETER_MM = 1.75
ROWS = 4


def num(s, default=0.0):
    """Parse a text field to float; blank/garbage -> default."""
    try:
        return float(str(s).strip().replace(",", "."))
    except ValueError:
        return default


def calc_row(needed, remaining, margin_pct):
    """Return (needed_with_margin, left_after, ok). ok is None if no data."""
    if needed <= 0:
        return 0.0, remaining, None
    need = needed * (1 + margin_pct / 100)
    return need, remaining - need, remaining - need >= 0


def grams_to_meters(g, material):
    area_cm2 = math.pi * (DIAMETER_MM / 20) ** 2  # mm -> cm radius
    return g / DENSITY[material] / area_cm2 / 100


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🦊 Filament Calc")
        self.configure(bg=BG, padx=14, pady=12)
        self.resizable(False, False)
        try:
            self.iconbitmap(default=_res("icon.ico"))
        except tk.TclError:
            pass
        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        self.style.configure("TCombobox", fieldbackground=PANEL, background=GOLD, foreground=GOLD)

        tk.Label(self, text="⚙  FILAMENT CALC", bg=BG, fg=GOLD, font=("Segoe UI", 16, "bold")).grid(
            row=0, column=0, columnspan=6, pady=(0, 8))

        # global settings
        top = tk.Frame(self, bg=BG)
        top.grid(row=1, column=0, columnspan=6, sticky="we", pady=4)
        self.material = tk.StringVar(value="PETG")
        self.margin = tk.StringVar(value="10")
        self.price = tk.StringVar(value="20")
        self.spool_g = tk.StringVar(value="1000")
        tk.Label(top, text="🧵 Material", bg=BG, fg=GOLD, font=FONT).pack(side="left")
        ttk.Combobox(top, textvariable=self.material, values=list(DENSITY), width=6, state="readonly").pack(
            side="left", padx=(4, 12))
        for label, var, w in (("🛡 Safety %", self.margin, 5), ("💲 Spool price", self.price, 6),
                              ("⚖ Spool g", self.spool_g, 6)):
            tk.Label(top, text=label, bg=BG, fg=GOLD, font=FONT).pack(side="left")
            self._entry(top, var, w).pack(side="left", padx=(4, 12))

        # per-color rows
        for c, h in enumerate(("🎨 Color", "🔥 Needed g", "📦 Left on spool g", "➜ After", "✔", "📏 Meters")):
            tk.Label(self, text=h, bg=BG, fg=DIM, font=("Segoe UI", 10, "bold")).grid(row=2, column=c, padx=4)
        self.rows = []
        for i, name in enumerate(("Orange", "White", "Black", "")):
            r = {"name": tk.StringVar(value=name), "need": tk.StringVar(), "left": tk.StringVar(value="250")}
            self._entry(self, r["name"], 10).grid(row=3 + i, column=0, padx=4, pady=3)
            self._entry(self, r["need"], 9).grid(row=3 + i, column=1, padx=4)
            self._entry(self, r["left"], 12).grid(row=3 + i, column=2, padx=4)
            r["after"] = tk.Label(self, text="-", bg=BG, fg=GOLD, font=FONT, width=10)
            r["ok"] = tk.Label(self, text="", bg=BG, font=("Segoe UI", 14, "bold"), width=3)
            r["m"] = tk.Label(self, text="-", bg=BG, fg=GOLD, font=FONT, width=8)
            r["after"].grid(row=3 + i, column=3)
            r["ok"].grid(row=3 + i, column=4)
            r["m"].grid(row=3 + i, column=5)
            self.rows.append(r)

        self.summary = tk.Label(self, text="", bg=PANEL, fg=GOLD, font=("Segoe UI", 12, "bold"),
                                justify="left", anchor="w", padx=10, pady=8)
        self.summary.grid(row=8, column=0, columnspan=6, sticky="we", pady=(10, 4))
        tk.Button(self, text="🔄 Clear", command=self.clear, bg=GOLD, fg=BG, relief="flat",
                  font=("Segoe UI", 10, "bold")).grid(row=9, column=0, columnspan=6, pady=4)

        for v in (self.material, self.margin, self.price, self.spool_g,
                  *[x for r in self.rows for x in (r["name"], r["need"], r["left"])]):
            v.trace_add("write", lambda *_: self.update_all())
        self.update_all()

    def _entry(self, parent, var, w):
        return tk.Entry(parent, textvariable=var, width=w, bg=PANEL, fg=GOLD, insertbackground=GOLD,
                        relief="flat", font=FONT, justify="center")

    def clear(self):
        for r in self.rows:
            r["need"].set("")

    def update_all(self):
        margin, price, spool = num(self.margin.get()), num(self.price.get()), num(self.spool_g.get(), 1000)
        total_need, cost, all_ok = 0.0, 0.0, True
        for r in self.rows:
            need, after, ok = calc_row(num(r["need"].get()), num(r["left"].get()), margin)
            if ok is None:
                r["after"].config(text="-")
                r["ok"].config(text="")
                r["m"].config(text="-")
                continue
            total_need += need
            cost += need / spool * price if spool > 0 else 0
            all_ok &= ok
            r["after"].config(text=f"{after:.1f} g", fg=GREEN if ok else RED)
            r["ok"].config(text="✔" if ok else "✖", fg=GREEN if ok else RED)
            r["m"].config(text=f"{grams_to_meters(need, self.material.get()):.1f} m")
        if total_need == 0:
            self.summary.config(text="Enter grams from the slicer (Needed g).", fg=DIM)
            return
        verdict = "✔ Everything fits" if all_ok else "✖ A spool is too low - swap or get more"
        self.summary.config(
            text=f"{verdict}\n🔥 Total with {margin:g}% margin: {total_need:.1f} g\n💲 Estimated cost: ${cost:.2f}",
            fg=GREEN if all_ok else RED)


def _res(name):
    import os, sys
    return os.path.join(getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__))), name)


if __name__ == "__main__":
    # self-check: 20.9 g + 10% margin on a 250 g spool -> 22.99 g used, fits
    need, after, ok = calc_row(20.9, 250, 10)
    assert abs(need - 22.99) < 1e-6 and ok and abs(after - 227.01) < 1e-6
    assert calc_row(300, 250, 0)[2] is False and calc_row(0, 250, 10)[2] is None
    assert num("1,5") == 1.5 and num("x") == 0.0
    assert abs(grams_to_meters(1000, "PETG") - 327.3) < 1  # ~327 m per kg of 1.75 PETG
    App().mainloop()
