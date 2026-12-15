"""Filament Calc - what % of a spool does a print use?

Enter the spool size (g) and the grams the slicer says the print uses.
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

        self.spool = tk.StringVar(value="1000")
        self.used = tk.StringVar()
        self._field("⚖  Spool total (g)", self.spool)
        presets = tk.Frame(self, bg=BG)
        presets.pack(pady=(0, 8))
        for g in (250, 500, 750, 1000, 2000):
            tk.Button(presets, text=f"{g}", width=5, command=lambda g=g: self.spool.set(str(g)), bg=PANEL,
                      fg=GOLD, activebackground=GOLD, activeforeground=BG, relief="flat",
                      font=("Segoe UI", 9, "bold")).pack(side="left", padx=2)
        self._field("🔥  Print uses (g)", self.used)

        self.pct = tk.Label(self, text="--%", bg=BG, fg=BRIGHT, font=("Segoe UI", 44, "bold"))
        self.pct.pack(pady=(10, 0))
        self.bar = tk.Canvas(self, width=340, height=26, bg=PANEL, highlightthickness=2,
                             highlightbackground=GOLD)
        self.bar.pack(pady=6)
        self.info = tk.Label(self, text="", bg=BG, fg=GOLD, font=("Segoe UI", 12), height=2)
        self.info.pack()

        for v in (self.spool, self.used):
            v.trace_add("write", lambda *_: self.refresh())
        self.refresh()

    def _field(self, label, var):
        tk.Label(self, text=label, bg=BG, fg=GOLD, font=FONT).pack(pady=(6, 2))
        tk.Entry(self, textvariable=var, width=14, bg=PANEL, fg=BRIGHT, insertbackground=GOLD, relief="flat",
                 font=("Segoe UI", 16, "bold"), justify="center", highlightthickness=2,
                 highlightbackground=DIM, highlightcolor=GOLD).pack()

    def refresh(self):
        spool, used = num(self.spool.get()), num(self.used.get())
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
    assert num("1,5") == 1.5 and num("x") == 0.0
    App().mainloop()
