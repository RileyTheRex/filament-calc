"""Filament Calc - what % of a spool does a print use?

Enter the spool size and what the print uses, each in grams or kilograms.
Run:  python filament_calc.py
"""
import tkinter as tk

BG, PANEL, GOLD, DIM, BRIGHT = "#0b0b0b", "#171717", "#d4af37", "#6f5d1c", "#ffd95a"
RED, GREEN = "#e05555", "#6fcf6f"
FONT = ("Segoe UI", 12)


def num(s):
    """Text field -> float; blank/garbage -> 0."""
    try:
        return float(str(s).strip().replace(",", "."))
    except ValueError:
        return 0.0


def to_grams(text, unit):
    """Field text + unit ('g' or 'kg') -> grams."""
    return num(text) * (1000 if unit == "kg" else 1)


def usage(spool, used):
    """Return (percent_used, grams_left). Percent is 0 if spool is not positive."""
    if spool <= 0:
        return 0.0, 0.0
    return used / spool * 100, spool - used


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🦊 Filament Calc")
        self.configure(bg=BG, padx=22, pady=16)
        self.resizable(False, False)
        try:
            self.iconbitmap(default=_res("icon.ico"))
        except tk.TclError:
            pass

        tk.Label(self, text="◆  FILAMENT CALC  ◆", bg=BG, fg=GOLD, font=("Segoe UI", 18, "bold")).pack()
        tk.Label(self, text="how much of the spool is this print?", bg=BG, fg=DIM, font=("Segoe UI", 10)).pack(
            pady=(0, 12))

        self.spool, self.used = tk.StringVar(value="1000"), tk.StringVar()
        self.spool_u, self.used_u = tk.StringVar(value="g"), tk.StringVar(value="g")
        self._field("⚖  Spool total", self.spool, self.spool_u)
        presets = tk.Frame(self, bg=BG)
        presets.pack(pady=(0, 8))
        for g in (250, 500, 750, 1000, 2000):
            tk.Button(presets, text=f"{g}", width=5, command=lambda g=g: (self.spool_u.set("g"), self.spool.set(str(g))), bg=PANEL,
                      fg=GOLD, activebackground=GOLD, activeforeground=BG, relief="flat",
                      font=("Segoe UI", 9, "bold")).pack(side="left", padx=2)
        self._field("🔥  Print uses", self.used, self.used_u)

        self.pct = tk.Label(self, text="--%", bg=BG, fg=BRIGHT, font=("Segoe UI", 44, "bold"))
        self.pct.pack(pady=(10, 0))
        self.bar = tk.Canvas(self, width=340, height=26, bg=PANEL, highlightthickness=2,
                             highlightbackground=GOLD)
        self.bar.pack(pady=6)
        self.info = tk.Label(self, text="", bg=BG, fg=GOLD, font=("Segoe UI", 12), height=2)
        self.info.pack()

        for v in (self.spool, self.used, self.spool_u, self.used_u):
            v.trace_add("write", lambda *_: self.refresh())
        self.refresh()

    def _field(self, label, var, unit):
        tk.Label(self, text=label, bg=BG, fg=GOLD, font=FONT).pack(pady=(6, 2))
        row = tk.Frame(self, bg=BG)
        row.pack()
        om = tk.OptionMenu(row, unit, "g", "kg")
        om.config(bg=PANEL, fg=GOLD, activebackground=GOLD, activeforeground=BG, relief="flat",
                  highlightthickness=0, font=("Segoe UI", 12, "bold"), width=3)
        om["menu"].config(bg=PANEL, fg=GOLD)
        om.pack(side="right", padx=(6, 0))
        tk.Entry(row, textvariable=var, width=11, bg=PANEL, fg=BRIGHT, insertbackground=GOLD, relief="flat",
                 font=("Segoe UI", 16, "bold"), justify="center", highlightthickness=2,
                 highlightbackground=DIM, highlightcolor=GOLD).pack(side="left")

    def refresh(self):
        spool, used = to_grams(self.spool.get(), self.spool_u.get()), to_grams(self.used.get(), self.used_u.get())
        pct, left = usage(spool, used)
        self.bar.delete("all")
        if used <= 0 or spool <= 0:
            self.pct.config(text="--%", fg=DIM)
            self.info.config(text="Enter spool size and print grams", fg=DIM)
            return
        over = left < 0
        color = RED if over else (GOLD if pct < 80 else "#ff9d3b")
        self.pct.config(text=f"{pct:.1f}%", fg=color)
        self.bar.create_rectangle(0, 0, 340 * min(pct, 100) / 100, 26, fill=color, width=0)
        self.info.config(
            text=(f"✖ Not enough! Short by {-left:.1f} g" if over else
                  f"✔ {left:.1f} g left on the spool"), fg=RED if over else GREEN)


def _res(name):
    import os, sys
    return os.path.join(getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__))), name)


if __name__ == "__main__":
    # self-check: 20.9 g of a 250 g spool = 8.36%, 229.1 g left
    p, l = usage(250, 20.9)
    assert abs(p - 8.36) < 1e-9 and abs(l - 229.1) < 1e-9
    assert usage(0, 5) == (0.0, 0.0) and usage(100, 150)[1] < 0
    assert to_grams("1.5", "kg") == 1500 and to_grams("20", "g") == 20
    assert num("1,5") == 1.5 and num("x") == 0.0
    App().mainloop()
