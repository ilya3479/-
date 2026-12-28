import tkinter as tk
import math
import re
import json
import os
from tkinter import filedialog

SETTINGS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "calc_settings.json")

# ============================================================
#  ЛОКАЛИЗАЦИЯ
# ============================================================

LANGUAGES = {
    "ru": "Русский", "en": "English", "tt": "Татарча",
    "uk": "Українська", "kk": "Қазақша", "de": "Deutsch",
    "fr": "Français", "es": "Español", "it": "Italiano",
    "pt": "Português", "pl": "Polski", "tr": "Türkçe",
    "ar": "العربية", "zh": "中文", "ja": "日本語",
    "ko": "한국어", "hi": "हिन्दी", "nl": "Nederlands",
    "sv": "Svenska", "cs": "Čeština",
}

TRANSLATIONS = {
    "ru": {
        "title": "Калькулятор", "normal": "Обычный", "extended": "Доп. клавиши",
        "graph": "График", "paint": "Рисование", "settings": "Настройки",
        "language": "Язык", "theme": "Тема",
        "theme_light": "Светлая", "theme_dark": "Тёмная", "theme_system": "Системная",
        "decimals": "Знаков после запятой", "sound": "Звук нажатия",
        "history": "История вычислений", "autoclear": "Автоочистка при ошибке",
        "thousands": "Разделитель тысяч", "reset": "Сбросить настройки",
        "clear": "Очистить", "save": "Сохранить", "error": "Ошибка",
        "functions": "Функции", "color": "Цвет", "size": "Размер", "eraser": "Ластик",
        "black": "чёрный", "red": "красный", "orange": "оранжевый",
        "gray": "серый", "purple": "фиолетовый",
        "graph_hint": "x, sin(x), sqrt(x),\n[3]sqrt(x), π, e, ^\nКолесо — зум, тяни — сдвиг",
        "close": "Закрыть", "history_title": "История", "no_history": "Пусто",
    },
    "en": {
        "title": "Calculator", "normal": "Normal", "extended": "Extra keys",
        "graph": "Graph", "paint": "Draw", "settings": "Settings",
        "language": "Language", "theme": "Theme",
        "theme_light": "Light", "theme_dark": "Dark", "theme_system": "System",
        "decimals": "Decimal places", "sound": "Key sound",
        "history": "Calculation history", "autoclear": "Auto-clear on error",
        "thousands": "Thousands separator", "reset": "Reset settings",
        "clear": "Clear", "save": "Save", "error": "Error",
        "functions": "Functions", "color": "Color", "size": "Size", "eraser": "Eraser",
        "black": "black", "red": "red", "orange": "orange",
        "gray": "gray", "purple": "purple",
        "graph_hint": "x, sin(x), sqrt(x),\n[3]sqrt(x), π, e, ^\nWheel — zoom, drag — move",
        "close": "Close", "history_title": "History", "no_history": "Empty",
    },
    "tt": {
        "title": "Калькулятор", "normal": "Гади", "extended": "Өстәмә төймәләр",
        "graph": "График", "paint": "Рәсем", "settings": "Көйләүләр",
        "language": "Тел", "theme": "Тема",
        "theme_light": "Якты", "theme_dark": "Караңгы", "theme_system": "Система",
        "decimals": "Унлыктан соң цифрлар", "sound": "Басу тавышы",
        "history": "Исәпләү тарихы", "autoclear": "Хатада авто-тазалау",
        "thousands": "Меңләр аергычы", "reset": "Көйләүләрне сброслау",
        "clear": "Тазалау", "save": "Саклау", "error": "Хата",
        "functions": "Функцияләр", "color": "Төс", "size": "Зурлык", "eraser": "Үчәргеч",
        "black": "кара", "red": "кызыл", "orange": "әфлисун",
        "gray": "соры", "purple": "шәмәхә",
        "graph_hint": "x, sin(x), sqrt(x),\n[3]sqrt(x), π, e, ^\nТәгәрмәч — зум, тарт — күчер",
        "close": "Ябу", "history_title": "Тарих", "no_history": "Буш",
    },
    "uk": {
        "title": "Калькулятор", "normal": "Звичайний", "extended": "Дод. клавіші",
        "graph": "Графік", "paint": "Малювання", "settings": "Налаштування",
        "language": "Мова", "theme": "Тема",
        "theme_light": "Світла", "theme_dark": "Темна", "theme_system": "Системна",
        "decimals": "Знаків після коми", "sound": "Звук натискання",
        "history": "Історія обчислень", "autoclear": "Автоочищення при помилці",
        "thousands": "Роздільник тисяч", "reset": "Скинути налаштування",
        "clear": "Очистити", "save": "Зберегти", "error": "Помилка",
        "functions": "Функції", "color": "Колір", "size": "Розмір", "eraser": "Гумка",
        "black": "чорний", "red": "червоний", "orange": "помаранчевий",
        "gray": "сірий", "purple": "фіолетовий",
        "graph_hint": "x, sin(x), sqrt(x),\n[3]sqrt(x), π, e, ^\nКолесо — зум, тягни — рух",
        "close": "Закрити", "history_title": "Історія", "no_history": "Порожньо",
    },
}

for _lang in LANGUAGES:
    if _lang not in TRANSLATIONS:
        TRANSLATIONS[_lang] = TRANSLATIONS["en"].copy()
    else:
        for _k, _v in TRANSLATIONS["en"].items():
            TRANSLATIONS[_lang].setdefault(_k, _v)


def tr(lang, key):
    return TRANSLATIONS.get(lang, TRANSLATIONS["en"]).get(
        key, TRANSLATIONS["en"].get(key, key))


# ============================================================
#  НАСТРОЙКИ
# ============================================================

DEFAULT_SETTINGS = {
    "language": "ru", "theme": "dark", "decimals": 12,
    "sound": True, "history": True, "autoclear": True, "thousands": False,
}


def load_settings():
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            out = DEFAULT_SETTINGS.copy()
            out.update({k: v for k, v in data.items() if k in DEFAULT_SETTINGS})
            return out
        except Exception:
            pass
    return DEFAULT_SETTINGS.copy()


def save_settings(settings):
    try:
        clean = {k: v for k, v in settings.items() if not k.startswith("_")}
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(clean, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


# ============================================================
#  МАТЕМАТИКА
# ============================================================

def nth_root(n, x):
    if n == 0:
        raise ValueError("root 0")
    if x < 0:
        if n % 2 == 1:
            return -((-x) ** (1.0 / n))
        raise ValueError("even root of negative")
    return x ** (1.0 / n)


def preprocess(expr):
    s = expr.replace("^", "**")
    s = s.replace("π", "pi")
    s = s.replace("√", "sqrt")
    s = re.sub(r"\[\s*([+-]?\d+(?:\.\d+)?)\s*\]\s*sqrt\s*\(",
               lambda m: f"nth_root({m.group(1)}, ", s)
    s = re.sub(r"\bsqrt\s*\(", "nth_root(2, ", s)
    return s


ALLOWED = {
    "nth_root": nth_root, "sqrt": math.sqrt, "abs": abs,
    "sin": math.sin, "cos": math.cos, "tan": math.tan,
    "asin": math.asin, "acos": math.acos, "atan": math.atan,
    "sinh": math.sinh, "cosh": math.cosh, "tanh": math.tanh,
    "log": math.log, "ln": math.log, "log10": math.log10,
    "log2": math.log2, "exp": math.exp,
    "pi": math.pi, "e": math.e,
}


def evaluate(expr, decimals=12):
    s = preprocess(expr)
    result = eval(s, {"__builtins__": {}}, ALLOWED)
    if isinstance(result, float):
        if result.is_integer():
            result = int(result)
        else:
            result = round(result, max(0, decimals))
    return result


def format_result(v, decimals, thousands):
    if isinstance(v, float):
        if v.is_integer():
            v = int(v)
        else:
            v = round(v, decimals)
    if thousands and isinstance(v, (int, float)):
        if isinstance(v, int):
            return f"{v:,}".replace(",", " ")
        return f"{v:,.{decimals}f}".replace(",", " ").rstrip("0").rstrip(".")
    return str(v)


def compile_function(expr):
    s = preprocess(expr)

    def f(x):
        ns = dict(ALLOWED)
        ns["x"] = x
        return eval(s, {"__builtins__": {}}, ns)

    return f


# ============================================================
#  ТЕМЫ
# ============================================================

THEMES = {
    "dark": {
        "bg": "#1b1b26", "panel": "#2c2c3f", "panel_active": "#3a3a52",
        "display_bg": "#0d0d14", "fg": "#ffffff", "fg_dim": "#8a8aa0",
        "op": "#3d3d8f", "op_active": "#4f4fb5",
        "func": "#35352a", "func_fg": "#ffd28a", "func_active": "#45452f",
        "clear": "#a83535", "clear_active": "#c24545",
        "equals": "#f06a2d", "equals_active": "#ff7d3f",
        "entry_bg": "#0d0d14", "canvas_bg": "#ffffff",
    },
    "light": {
        "bg": "#f2f2f7", "panel": "#e3e3ec", "panel_active": "#cfcfe0",
        "display_bg": "#ffffff", "fg": "#111122", "fg_dim": "#6a6a85",
        "op": "#5a5ad0", "op_active": "#4040b0",
        "func": "#f0e0a0", "func_fg": "#7a5a00", "func_active": "#e0d080",
        "clear": "#e06060", "clear_active": "#c04040",
        "equals": "#ff9040", "equals_active": "#e07020",
        "entry_bg": "#ffffff", "canvas_bg": "#ffffff",
    },
}


# ============================================================
#  ГРАФИК
# ============================================================

class GraphWidget(tk.Canvas):
    def __init__(self, master, theme, **kw):
        super().__init__(master, bg="#ffffff", highlightthickness=0, **kw)
        self.funcs = []
        self.scale = 40.0
        self.cx = 0.0
        self.cy = 0.0
        self._drag = None
        self.theme = theme
        self.bind("<Configure>", lambda e: self.redraw())
        self.bind("<ButtonPress-1>", self._on_press)
        self.bind("<B1-Motion>", self._on_drag)
        self.bind("<ButtonRelease-1>", lambda e: setattr(self, "_drag", None))
        self.bind("<MouseWheel>", self._on_wheel)
        self.bind("<Button-4>", lambda e: self._zoom(1.1))
        self.bind("<Button-5>", lambda e: self._zoom(1 / 1.1))

    def set_theme(self, theme):
        self.theme = theme
        self.redraw()

    def w2s(self, wx, wy):
        w, h = self.winfo_width(), self.winfo_height()
        return (w / 2 + (wx - self.cx) * self.scale,
                h / 2 - (wy - self.cy) * self.scale)

    def s2w(self, sx, sy):
        w, h = self.winfo_width(), self.winfo_height()
        return (self.cx + (sx - w / 2) / self.scale,
                self.cy - (sy - h / 2) / self.scale)

    def _on_press(self, e):
        self._drag = (e.x, e.y, self.cx, self.cy)

    def _on_drag(self, e):
        if not self._drag:
            return
        sx, sy, cx0, cy0 = self._drag
        self.cx = cx0 - (e.x - sx) / self.scale
        self.cy = cy0 + (e.y - sy) / self.scale
        self.redraw()

    def _on_wheel(self, e):
        self._zoom(1.15 if e.delta > 0 else 1 / 1.15)

    def _zoom(self, k):
        self.scale = max(2.0, min(400.0, self.scale * k))
        self.redraw()

    def redraw(self):
        self.delete("all")
        w, h = self.winfo_width(), self.winfo_height()
        if w < 2 or h < 2:
            return
        step = self._nice_step()
        xmin, ymax = self.s2w(0, 0)
        xmax, ymin = self.s2w(w, h)
        grid = "#e8e8f0" if self.theme == "dark" else "#d8d8e3"
        axis = "#333" if self.theme == "dark" else "#555"

        gx = math.floor(xmin / step) * step
        while gx <= xmax + step:
            sx, _ = self.w2s(gx, 0)
            if 0 <= sx <= w:
                self.create_line(sx, 0, sx, h, fill=grid)
            gx += step
        gy = math.floor(ymin / step) * step
        while gy <= ymax + step:
            _, sy = self.w2s(0, gy)
            if 0 <= sy <= h:
                self.create_line(0, sy, w, sy, fill=grid)
            gy += step

        ox, oy = self.w2s(0, 0)
        self.create_line(ox, 0, ox, h, fill=axis)
        self.create_line(0, oy, w, oy, fill=axis)

        for (f, color, _label) in self.funcs:
            self._plot(f, color)

    def _nice_step(self):
        target = 60.0 / self.scale
        if target <= 0:
            return 1.0
        exp = math.floor(math.log10(target))
        base = 10 ** exp
        for m in (1, 2, 5, 10):
            if target <= m * base:
                return m * base
        return 10 * base

    def _plot(self, f, color):
        w, h = self.winfo_width(), self.winfo_height()
        if w < 2:
            return
        pts = []
        prev = None
        for sx in range(0, w + 1, 1):
            wx = self.cx + (sx - w / 2) / self.scale
            try:
                wy = f(wx)
                if isinstance(wy, complex) or not math.isfinite(wy):
                    raise ValueError
            except Exception:
                if len(pts) >= 2:
                    self.create_line(pts, fill=color, width=2)
                pts = []
                prev = None
                continue
            _, sy = self.w2s(wx, wy)
            if prev is not None and abs(sy - prev) > h * 3:
                if len(pts) >= 2:
                    self.create_line(pts, fill=color, width=2)
                pts = []
            pts.append((sx, sy))
            prev = sy
        if len(pts) >= 2:
            self.create_line(pts, fill=color, width=2)

    def add_function(self, f, color, label):
        self.funcs = [fn for fn in self.funcs if fn[2] != label]
        if f is not None:
            self.funcs.append((f, color, label))
        self.redraw()

    def remove_function(self, label):
        self.funcs = [fn for fn in self.funcs if fn[2] != label]
        self.redraw()


# ============================================================
#  РИСОВАНИЕ
# ============================================================

class PaintWidget(tk.Frame):
    COLORS = [
        ("black", "#000000"), ("red", "#d92b2b"),
        ("orange", "#f07a1a"), ("gray", "#7a7a7a"),
        ("purple", "#7a3fb3"),
    ]

    def __init__(self, master, app, **kw):
        super().__init__(master, bg=app.theme["bg"], **kw)
        self.app = app
        self.theme = app.theme
        self.lang = app.settings["language"]

        panel = tk.Frame(self, bg=self.theme["bg"], width=130)
        panel.pack(side="right", fill="y", padx=(8, 0))
        panel.pack_propagate(False)

        tk.Label(panel, text=tr(self.lang, "color"),
                 bg=self.theme["bg"], fg=self.theme["fg_dim"],
                 font=("Segoe UI", 10)).pack(anchor="w")

        self.color_var = tk.StringVar(value="#000000")
        for name_key, hexc in self.COLORS:
            row = tk.Frame(panel, bg=self.theme["bg"])
            row.pack(fill="x", pady=2)
            sw = tk.Frame(row, bg=hexc, width=26, height=26,
                          highlightthickness=2,
                          highlightbackground=self.theme["bg"])
            sw.pack(side="left")
            sw.bind("<Button-1>", lambda e, c=hexc: self.select_color(c))
            tk.Radiobutton(
                row, text=tr(self.lang, name_key),
                variable=self.color_var, value=hexc,
                bg=self.theme["bg"], fg=self.theme["fg"],
                selectcolor=self.theme["panel"],
                activebackground=self.theme["bg"],
                font=("Segoe UI", 9),
                command=lambda c=hexc: self.select_color(c)
            ).pack(side="left", padx=(4, 0))

        tk.Label(panel, text=tr(self.lang, "size"),
                 bg=self.theme["bg"], fg=self.theme["fg_dim"],
                 font=("Segoe UI", 10)).pack(anchor="w", pady=(12, 0))

        self.size_var = tk.IntVar(value=4)
        tk.Scale(
            panel, from_=1, to=30, orient="horizontal",
            variable=self.size_var, bg=self.theme["bg"],
            fg=self.theme["fg"], highlightthickness=0,
            troughcolor=self.theme["panel"],
            activebackground=self.theme["op"], length=100
        ).pack(anchor="w")

        self.eraser_var = tk.BooleanVar(value=False)
        tk.Checkbutton(
            panel, text=tr(self.lang, "eraser"), variable=self.eraser_var,
            bg=self.theme["bg"], fg=self.theme["func_fg"],
            selectcolor=self.theme["panel"],
            activebackground=self.theme["bg"],
            font=("Segoe UI", 10), command=self._toggle_eraser
        ).pack(anchor="w", pady=(8, 0))

        tk.Button(
            panel, text=tr(self.lang, "clear"), bg=self.theme["clear"],
            fg="#fff", relief="flat", bd=0, pady=6,
            command=self.clear_canvas
        ).pack(fill="x", pady=(8, 0))
        tk.Button(
            panel, text=tr(self.lang, "save"), bg=self.theme["op"],
            fg="#fff", relief="flat", bd=0, pady=6,
            command=self.save_canvas
        ).pack(fill="x", pady=(4, 0))

        self.canvas = tk.Canvas(self, bg="#ffffff", highlightthickness=0,
                                cursor="pencil")
        self.canvas.pack(side="left", fill="both", expand=True)

        self._last = None
        self.current_color = "#000000"
        self.canvas.bind("<ButtonPress-1>", self._start)
        self.canvas.bind("<B1-Motion>", self._draw)
        self.canvas.bind("<ButtonRelease-1>", self._end)

    def select_color(self, c):
        self.current_color = c
        self.color_var.set(c)
        if self.eraser_var.get():
            self.eraser_var.set(False)
            self._toggle_eraser()

    def _toggle_eraser(self):
        self.canvas.config(cursor="circle" if self.eraser_var.get() else "pencil")

    def _start(self, e):
        self._last = (e.x, e.y)

    def _draw(self, e):
        if self._last is None:
            return
        size = self.size_var.get()
        color = "#ffffff" if self.eraser_var.get() else self.current_color
        x1, y1 = self._last
        self.canvas.create_line(x1, y1, e.x, e.y, fill=color, width=size,
                                capstyle="round", smooth=True)
        self._last = (e.x, e.y)

    def _end(self, e):
        self._last = None

    def clear_canvas(self):
        self.canvas.delete("all")

    def save_canvas(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".ps",
            filetypes=[("PostScript", "*.ps"), ("All files", "*.*")]
        )
        if path:
            self.canvas.postscript(file=path)


# ============================================================
#  ОКНО НАСТРОЕК
# ============================================================

class SettingsWindow(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.title(tr(app.settings["language"], "settings"))
        self.configure(bg=app.theme["bg"])
        self.resizable(False, False)
        self.transient(app)
        self.grab_set()

        lang = app.settings["language"]
        th = app.theme

        tk.Label(self, text=tr(lang, "language"), bg=th["bg"], fg=th["fg"],
                 font=("Segoe UI", 10)).pack(anchor="w", padx=16, pady=(14, 2))

        self.lang_var = tk.StringVar(value=LANGUAGES[lang])
        lang_menu = tk.OptionMenu(self, self.lang_var, *LANGUAGES.values(),
                                   command=self._change_language)
        lang_menu.config(bg=th["panel"], fg=th["fg"], relief="flat",
                         activebackground=th["panel_active"],
                         highlightthickness=0)
        lang_menu["menu"].config(bg=th["panel"], fg=th["fg"])
        lang_menu.pack(fill="x", padx=16)

        tk.Label(self, text=tr(lang, "theme"), bg=th["bg"], fg=th["fg"],
                 font=("Segoe UI", 10)).pack(anchor="w", padx=16, pady=(14, 2))

        self.theme_var = tk.StringVar(value=app.settings["theme"])
        theme_frame = tk.Frame(self, bg=th["bg"])
        theme_frame.pack(fill="x", padx=16)
        for key in ("light", "dark", "system"):
            tk.Radiobutton(
                theme_frame, text=tr(lang, f"theme_{key}"),
                variable=self.theme_var, value=key,
                bg=th["bg"], fg=th["fg"], selectcolor=th["panel"],
                activebackground=th["bg"], font=("Segoe UI", 10),
                command=self._change_theme
            ).pack(side="left", padx=(0, 10))

        tk.Label(self, text=f'{tr(lang, "decimals")}: {app.settings["decimals"]}',
                 bg=th["bg"], fg=th["fg"],
                 font=("Segoe UI", 10)).pack(anchor="w", padx=16, pady=(14, 2))
        self.dec_var = tk.IntVar(value=app.settings["decimals"])
        tk.Scale(
            self, from_=5, to=18, orient="horizontal",
            variable=self.dec_var, bg=th["bg"], fg=th["fg"],
            highlightthickness=0, troughcolor=th["panel"],
            activebackground=th["op"], length=260,
            command=lambda v: self._change_decimals(int(float(v)))
        ).pack(padx=16)

        self.sound_var = tk.BooleanVar(value=app.settings["sound"])
        self.hist_var = tk.BooleanVar(value=app.settings["history"])
        self.auto_var = tk.BooleanVar(value=app.settings["autoclear"])
        self.thou_var = tk.BooleanVar(value=app.settings["thousands"])

        for var, key, cmd in (
            (self.sound_var, "sound", self._change_sound),
            (self.hist_var, "history", self._change_history),
            (self.auto_var, "autoclear", self._change_autoclear),
            (self.thou_var, "thousands", self._change_thousands),
        ):
            tk.Checkbutton(
                self, text=tr(lang, key), variable=var,
                bg=th["bg"], fg=th["fg"], selectcolor=th["panel"],
                activebackground=th["bg"], font=("Segoe UI", 10),
                command=cmd
            ).pack(anchor="w", padx=16, pady=(6, 0))

        tk.Button(self, text=tr(lang, "reset"), bg=th["clear"], fg="#fff",
                  relief="flat", bd=0, pady=8,
                  command=self._reset).pack(fill="x", padx=16, pady=(16, 6))

        tk.Button(self, text=tr(lang, "close"), bg=th["panel"], fg=th["fg"],
                  relief="flat", bd=0, pady=8,
                  command=self.destroy).pack(fill="x", padx=16, pady=(0, 14))

    def _change_language(self, value):
        for code, name in LANGUAGES.items():
            if name == value:
                self.app.settings["language"] = code
                break
        self.app.apply_settings(reload_ui=True)
        self.destroy()
        SettingsWindow(self.app)

    def _change_theme(self):
        self.app.settings["theme"] = self.theme_var.get()
        self.app.apply_settings(reload_ui=True)

    def _change_decimals(self, v):
        self.app.settings["decimals"] = v
        self.app.apply_settings()

    def _change_sound(self):
        self.app.settings["sound"] = self.sound_var.get()
        self.app.apply_settings()

    def _change_history(self):
        self.app.settings["history"] = self.hist_var.get()
        self.app.apply_settings(reload_ui=True)

    def _change_autoclear(self):
        self.app.settings["autoclear"] = self.auto_var.get()
        self.app.apply_settings()

    def _change_thousands(self):
        self.app.settings["thousands"] = self.thou_var.get()
        self.app.apply_settings()

    def _reset(self):
        self.app.settings.update(DEFAULT_SETTINGS)
        self.app.apply_settings(reload_ui=True)
        self.destroy()
        SettingsWindow(self.app)


# ============================================================
#  ОСНОВНОЕ ОКНО
# ============================================================

GRAPH_COLORS = ["#c74440", "#2d70b3", "#388c46", "#fa7e19", "#6042a6"]


class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.settings = load_settings()
        self.mode = "normal"
        self.graph_functions = {}
        self._rows = {}
        self.history_log = []
        self.graph_frame = None
        self.paint_frame = None

        self.apply_theme_colors()
        self.geometry("420x620")
        self.resizable(False, False)
        self.build_ui()
        self.display.focus_set()

    def apply_theme_colors(self):
        theme_name = self.settings["theme"]
        if theme_name == "system":
            theme_name = "dark"
        self.theme = THEMES[theme_name]
        self.settings["_theme"] = self.theme
        self.configure(bg=self.theme["bg"])

    def t(self, key):
        return tr(self.settings["language"], key)

    def build_ui(self):
        th = self.theme
        for w in self.winfo_children():
            w.destroy()
        self.graph_frame = None
        self.paint_frame = None

        top = tk.Frame(self, bg=th["bg"])
        top.pack(fill="x", padx=14, pady=(12, 0))

        self.mode_buttons = {}
        for label_key, m in (("normal", "normal"),
                             ("extended", "extended"),
                             ("graph", "graph"),
                             ("paint", "paint")):
            b = tk.Button(
                top, text=self.t(label_key), font=("Segoe UI", 9),
                bg=th["panel"], fg=th["fg"], relief="flat", bd=0,
                padx=8, pady=6, command=lambda mm=m: self.set_mode(mm)
            )
            b.pack(side="left", padx=(0, 4))
            self.mode_buttons[m] = b

        self.btn_settings = tk.Button(
            top, text="⚙", font=("Segoe UI", 12),
            bg=th["panel"], fg=th["fg"], relief="flat", bd=0,
            padx=8, pady=4, command=self.open_settings
        )
        self.btn_settings.pack(side="right", fill="x", expand=True, padx=(4, 0))

        self.history = tk.Label(
            self, text="", anchor="e", bg=th["bg"], fg=th["fg_dim"],
            font=("Consolas", 12)
        )
        self.history.pack(fill="x", padx=14, pady=(10, 0))

        self.display = tk.Entry(
            self, justify="right", bg=th["entry_bg"], fg=th["fg"],
            insertbackground=th["fg"], relief="flat",
            font=("Consolas", 22)
        )
        self.display.pack(fill="x", padx=14, pady=(4, 10), ipady=8)
        self.display.bind("<Return>", lambda e: self.calculate())
        self.display.bind("<KP_Enter>", lambda e: self.calculate())

        self.body = tk.Frame(self, bg=th["bg"])
        self.body.pack(fill="both", expand=True, padx=14, pady=(0, 14))

        self.keypad_frame = tk.Frame(self.body, bg=th["bg"])
        self.keypad_frame.pack(fill="both", expand=True)

        self.update_mode_buttons()
        self.build_keypad("normal")
        self.display.focus_set()

    # ----------------------------------------------------------

    def update_mode_buttons(self):
        th = self.theme
        for m, b in self.mode_buttons.items():
            b.config(bg=th["op"] if m == self.mode else th["panel"],
                     fg=th["fg"])

    def set_mode(self, mode):
        self.mode = mode
        self.update_mode_buttons()
        th = self.theme

        self.keypad_frame.pack_forget()
        if self.graph_frame is not None:
            self.graph_frame.pack_forget()
        if self.paint_frame is not None:
            self.paint_frame.pack_forget()

        if mode in ("graph", "paint"):
            self.history.pack_forget()
            self.display.pack_forget()
        else:
            if not self.history.winfo_ismapped():
                self.history.pack(fill="x", padx=14, pady=(10, 0),
                                  before=self.body)
                self.display.pack(fill="x", padx=14, pady=(4, 10), ipady=8,
                                  before=self.body)

        if mode in ("normal", "extended"):
            self.geometry("420x620")
            self.keypad_frame.pack(fill="both", expand=True)
            self.build_keypad(mode)
            self.display.focus_set()
        elif mode == "graph":
            self.geometry("720x620")
            if self.graph_frame is None:
                self.build_graph_frame()
            self.graph_frame.pack(fill="both", expand=True)
        elif mode == "paint":
            self.geometry("820x640")
            if self.paint_frame is None:
                self.paint_frame = PaintWidget(self.body, self)
            self.paint_frame.pack(fill="both", expand=True)

    # ----------------------------------------------------------

    def build_keypad(self, mode):
        for w in self.keypad_frame.winfo_children():
            w.destroy()
        th = self.theme

        normal_layout = [
            ("C", "clear", "clear"), ("⌫", "back", "func"),
            ("(", "(", "func"), (")", ")", "func"), ("÷", "/", "op"),
            ("7", "7", "digit"), ("8", "8", "digit"), ("9", "9", "digit"),
            ("√", "sqrt()", "func"), ("×", "*", "op"),
            ("4", "4", "digit"), ("5", "5", "digit"), ("6", "6", "digit"),
            ("x²", "^2", "func"), ("−", "-", "op"),
            ("1", "1", "digit"), ("2", "2", "digit"), ("3", "3", "digit"),
            ("%", "%", "func"), ("+", "+", "op"),
            ("+/−", "neg", "func"), ("0", "0", "digit"), (".", ".", "digit"),
            ("xʸ", "^", "func"), ("=", "calculate", "equals"),
        ]

        extended_extra = [
            ("π", "π", "func"), ("e", "e", "func"),
            ("sin", "sin(", "func"), ("cos", "cos(", "func"),
            ("tan", "tan(", "func"), ("log", "log(", "func"),
            ("ln", "ln(", "func"), ("10ˣ", "10^", "func"),
            ("[n]√", "[3]sqrt()", "func"), ("abs", "abs(", "func"),
        ]

        layout = extended_extra + normal_layout if mode == "extended" else normal_layout

        colors = {
            "digit": (th["panel"], th["panel_active"], th["fg"]),
            "op": (th["op"], th["op_active"], th["fg"]),
            "func": (th["func"], th["func_active"], th["func_fg"]),
            "clear": (th["clear"], th["clear_active"], "#ffffff"),
            "equals": (th["equals"], th["equals_active"], "#ffffff"),
        }

        for i, (text, action, style) in enumerate(layout):
            row, col = divmod(i, 5)
            bg, active, fg = colors[style]
            b = tk.Button(
                self.keypad_frame, text=text,
                font=("Segoe UI", 13, "bold" if style == "equals" else "normal"),
                bg=bg, fg=fg, activebackground=active, activeforeground=fg,
                relief="flat", bd=0, padx=4, pady=10,
                command=lambda a=action: self.handle(a)
            )
            b.grid(row=row, column=col, sticky="nsew", padx=4, pady=4)

        for c in range(5):
            self.keypad_frame.columnconfigure(c, weight=1)
        for r in range((len(layout) + 4) // 5):
            self.keypad_frame.rowconfigure(r, weight=1)

    # ----------------------------------------------------------

    def build_graph_frame(self):
        th = self.theme
        self.graph_frame = tk.Frame(self.body, bg=th["bg"])

        left = tk.Frame(self.graph_frame, bg=th["bg"], width=220)
        left.pack(side="left", fill="y", padx=(0, 8))
        left.pack_propagate(False)

        tk.Label(left, text=self.t("functions"), bg=th["bg"], fg=th["fg_dim"],
                 font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 4))

        self.func_list = tk.Frame(left, bg=th["bg"])
        self.func_list.pack(fill="x")

        add_row = tk.Frame(left, bg=th["bg"])
        add_row.pack(fill="x", pady=(8, 0))

        self.new_expr = tk.Entry(add_row, bg=th["entry_bg"], fg=th["fg"],
                                 insertbackground=th["fg"], relief="flat",
                                 font=("Consolas", 12))
        self.new_expr.pack(side="left", fill="x", expand=True, ipady=4)
        self.new_expr.insert(0, "sin(x)")
        self.new_expr.bind("<Return>", lambda e: self.add_graph_function())

        tk.Button(add_row, text="+", bg=th["op"], fg="#fff", relief="flat",
                  bd=0, padx=8, command=self.add_graph_function
                  ).pack(side="left", padx=(4, 0))

        tk.Label(left, text=self.t("graph_hint"), bg=th["bg"], fg=th["fg_dim"],
                 justify="left", font=("Segoe UI", 8)).pack(anchor="w",
                                                             pady=(10, 0))

        self.graph_canvas = GraphWidget(self.graph_frame, self.settings["theme"])
        self.graph_canvas.pack(side="left", fill="both", expand=True)

    def add_graph_function(self):
        expr = self.new_expr.get().strip()
        if not expr:
            return
        try:
            f = compile_function(expr)
            f(0.0)
        except Exception as err:
            self.history.config(text=f'{self.t("error")}: {err}')
            return
        color = GRAPH_COLORS[len(self.graph_functions) % len(GRAPH_COLORS)]
        if expr in self.graph_functions:
            self.graph_canvas.remove_function(expr)
            self.remove_function_row(expr)
        self.graph_functions[expr] = color
        self.graph_canvas.add_function(f, color, expr)
        self.add_function_row(expr, color)
        self.new_expr.delete(0, tk.END)

    def add_function_row(self, expr, color):
        th = self.theme
        row = tk.Frame(self.func_list, bg=th["bg"])
        row.pack(fill="x", pady=2)
        tk.Label(row, text="●", fg=color, bg=th["bg"],
                 font=("Segoe UI", 12)).pack(side="left")
        tk.Label(row, text=expr, fg=th["fg"], bg=th["bg"],
                 font=("Consolas", 10), anchor="w").pack(side="left", padx=(4, 0))
        tk.Button(row, text="✕", bg=th["bg"], fg=th["clear"],
                  relief="flat", bd=0, font=("Segoe UI", 10),
                  activebackground=th["bg"],
                  command=lambda e=expr: self.remove_graph_function(e)
                  ).pack(side="right")
        self._rows[expr] = row

    def remove_function_row(self, expr):
        if expr in self._rows:
            self._rows[expr].destroy()
            del self._rows[expr]

    def remove_graph_function(self, expr):
        self.graph_canvas.remove_function(expr)
        self.graph_functions.pop(expr, None)
        self.remove_function_row(expr)

    # ----------------------------------------------------------

    def open_settings(self):
        SettingsWindow(self)

    def apply_settings(self, reload_ui=False):
        save_settings(self.settings)
        self.apply_theme_colors()
        if reload_ui:
            self.build_ui()
        else:
            # обновляем только тему без пересборки
            if self.graph_canvas_exists():
                pass

    def graph_canvas_exists(self):
        return hasattr(self, "graph_canvas")

    # ----------------------------------------------------------

    def handle(self, action):
        if action == "calculate":
            self.calculate()
        elif action == "clear":
            self.display.delete(0, tk.END)
        elif action == "back":
            cur = self.display.get()
            self.display.delete(0, tk.END)
            self.display.insert(0, cur[:-1])
        elif action == "neg":
            cur = self.display.get()
            m = re.search(r"(-?\d+(?:\.\d+)?)$", cur)
            if m:
                num = m.group(1)
                start = m.start(1)
                if num.startswith("-"):
                    cur = cur[:start] + num[1:]
                else:
                    cur = cur[:start] + "-" + num
                self.display.delete(0, tk.END)
                self.display.insert(0, cur)
        else:
            self.display.insert(tk.END, action)
        self.display.focus_set()

    def calculate(self):
        expr = self.display.get().strip()
        if not expr:
            return
        try:
            result = evaluate(expr, self.settings["decimals"])
            self.history.config(text=expr)
            self.display.delete(0, tk.END)
            self.display.insert(0,
                                format_result(result, self.settings["decimals"],
                                              self.settings["thousands"]))
        except Exception as err:
            self.history.config(text=f'{self.t("error")}: {err}')
            if self.settings["autoclear"]:
                self.display.delete(0, tk.END)


if __name__ == "__main__":
    Calculator().mainloop()
