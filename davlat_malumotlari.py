import tkinter as tk
from tkinter import ttk, messagebox
import urllib.request
import json
import threading

# ─── Ma'lumotlar bazasi (offline) ───────────────────────────────────────────
DAVLATLAR = {
    "Oʻzbekiston": {
        "poytaxt": "Toshkent",
        "pul": "Oʻzbek soʻmi (UZS)",
        "aholi": "37,000,000",
        "til": "Oʻzbek tili",
        "maydon": "448,978 km²",
        "bayroq": "🇺🇿",
    },
    "Rossiya": {
        "poytaxt": "Moskva",
        "pul": "Rossiya rubli (RUB)",
        "aholi": "144,000,000",
        "til": "Rus tili",
        "maydon": "17,098,242 km²",
        "bayroq": "🇷🇺",
    },
    "AQSh": {
        "poytaxt": "Vashington D.C.",
        "pul": "AQSH dollari (USD)",
        "aholi": "331,000,000",
        "til": "Ingliz tili",
        "maydon": "9,833,517 km²",
        "bayroq": "🇺🇸",
    },
    "Xitoy": {
        "poytaxt": "Pekin",
        "pul": "Xitoy yuani (CNY)",
        "aholi": "1,400,000,000",
        "til": "Xitoy tili (Mandarin)",
        "maydon": "9,596,960 km²",
        "bayroq": "🇨🇳",
    },
    "Germaniya": {
        "poytaxt": "Berlin",
        "pul": "Yevro (EUR)",
        "aholi": "83,000,000",
        "til": "Nemis tili",
        "maydon": "357,114 km²",
        "bayroq": "🇩🇪",
    },
    "Fransiya": {
        "poytaxt": "Parij",
        "pul": "Yevro (EUR)",
        "aholi": "67,000,000",
        "til": "Fransuz tili",
        "maydon": "551,695 km²",
        "bayroq": "🇫🇷",
    },
    "Yaponiya": {
        "poytaxt": "Tokio",
        "pul": "Yapon iyenasi (JPY)",
        "aholi": "125,000,000",
        "til": "Yapon tili",
        "maydon": "377,975 km²",
        "bayroq": "🇯🇵",
    },
    "Hindiston": {
        "poytaxt": "Nyu-Dehli",
        "pul": "Hindiston rupiyasi (INR)",
        "aholi": "1,380,000,000",
        "til": "Hind tili, Ingliz tili",
        "maydon": "3,287,263 km²",
        "bayroq": "🇮🇳",
    },
    "Braziliya": {
        "poytaxt": "Braziliya",
        "pul": "Braziliya reali (BRL)",
        "aholi": "213,000,000",
        "til": "Portugalcha",
        "maydon": "8,515,767 km²",
        "bayroq": "🇧🇷",
    },
    "Kanada": {
        "poytaxt": "Ottawa",
        "pul": "Kanada dollari (CAD)",
        "aholi": "38,000,000",
        "til": "Ingliz tili, Fransuz tili",
        "maydon": "9,984,670 km²",
        "bayroq": "🇨🇦",
    },
    "Avstraliya": {
        "poytaxt": "Kanberra",
        "pul": "Avstraliya dollari (AUD)",
        "aholi": "25,000,000",
        "til": "Ingliz tili",
        "maydon": "7,692,024 km²",
        "bayroq": "🇦🇺",
    },
    "Turkiya": {
        "poytaxt": "Anqara",
        "pul": "Turk lirasi (TRY)",
        "aholi": "84,000,000",
        "til": "Turk tili",
        "maydon": "783,562 km²",
        "bayroq": "🇹🇷",
    },
    "Qozogʻiston": {
        "poytaxt": "Ostona (Nur-Sulton)",
        "pul": "Qozogʻiston tengesi (KZT)",
        "aholi": "19,000,000",
        "til": "Qozoq tili, Rus tili",
        "maydon": "2,724,900 km²",
        "bayroq": "🇰🇿",
    },
    "Misr": {
        "poytaxt": "Qohira",
        "pul": "Misr funti (EGP)",
        "aholi": "102,000,000",
        "til": "Arab tili",
        "maydon": "1,002,450 km²",
        "bayroq": "🇪🇬",
    },
    "Italiya": {
        "poytaxt": "Rim",
        "pul": "Yevro (EUR)",
        "aholi": "60,000,000",
        "til": "Italyan tili",
        "maydon": "301,340 km²",
        "bayroq": "🇮🇹",
    },
}

# ─── Ranglar ─────────────────────────────────────────────────────────────────
BG         = "#0f172a"
CARD_BG    = "#1e293b"
ACCENT     = "#38bdf8"
ACCENT2    = "#818cf8"
TEXT_MAIN  = "#f1f5f9"
TEXT_MUTED = "#94a3b8"
BORDER     = "#334155"
SUCCESS    = "#4ade80"
WARNING    = "#fbbf24"

# ─── Asosiy ilova ─────────────────────────────────────────────────────────────
class DavlatApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🌍 Davlat Ma'lumotlari")
        self.geometry("680x700")
        self.resizable(False, False)
        self.configure(bg=BG)
        self._center_window()
        self._build_ui()

    def _center_window(self):
        self.update_idletasks()
        w, h = 680, 700
        x = (self.winfo_screenwidth()  - w) // 2
        y = (self.winfo_screenheight() - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")

    # ── UI qurilishi ──────────────────────────────────────────────────────────
    def _build_ui(self):
        # ---- Sarlavha ----
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=30, pady=(28, 0))

        tk.Label(
            header, text="🌍  Davlat Ma'lumotlari",
            font=("Segoe UI", 22, "bold"),
            fg=ACCENT, bg=BG
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Davlat nomini kiriting yoki ro'yxatdan tanlang",
            font=("Segoe UI", 10),
            fg=TEXT_MUTED, bg=BG
        ).pack(anchor="w", pady=(2, 0))

        self._divider(self)

        # ---- Qidiruv qatori ----
        search_frame = tk.Frame(self, bg=BG)
        search_frame.pack(fill="x", padx=30, pady=(10, 0))

        tk.Label(
            search_frame, text="Davlat nomi:",
            font=("Segoe UI", 11, "bold"),
            fg=TEXT_MAIN, bg=BG
        ).pack(anchor="w", pady=(0, 6))

        entry_row = tk.Frame(search_frame, bg=BG)
        entry_row.pack(fill="x")

        self.entry_var = tk.StringVar()
        self.entry_var.trace_add("write", self._on_type)

        self.entry = tk.Entry(
            entry_row,
            textvariable=self.entry_var,
            font=("Segoe UI", 13),
            bg=CARD_BG, fg=TEXT_MAIN,
            insertbackground=ACCENT,
            relief="flat",
            bd=0,
            highlightthickness=2,
            highlightbackground=BORDER,
            highlightcolor=ACCENT,
        )
        self.entry.pack(side="left", fill="x", expand=True, ipady=10, ipadx=10)
        self.entry.bind("<Return>", lambda e: self._search())
        self.entry.bind("<FocusIn>",  lambda e: self.entry.config(highlightbackground=ACCENT))
        self.entry.bind("<FocusOut>", lambda e: self.entry.config(highlightbackground=BORDER))

        self.btn_search = tk.Button(
            entry_row, text="  🔍 Qidirish  ",
            font=("Segoe UI", 11, "bold"),
            bg=ACCENT, fg="#0f172a",
            activebackground="#7dd3fc",
            activeforeground="#0f172a",
            relief="flat", cursor="hand2",
            command=self._search
        )
        self.btn_search.pack(side="left", padx=(8, 0), ipady=8, ipadx=4)

        # ---- Autocomplete ro'yxat ----
        self.listbox_frame = tk.Frame(search_frame, bg=BORDER)
        self.listbox_frame.pack(fill="x", pady=(2, 0))
        self.listbox_frame.pack_forget()          # dastlab yashirilgan

        self.listbox = tk.Listbox(
            self.listbox_frame,
            font=("Segoe UI", 11),
            bg=CARD_BG, fg=TEXT_MAIN,
            selectbackground=ACCENT,
            selectforeground="#0f172a",
            relief="flat", bd=0,
            highlightthickness=0,
            activestyle="none",
            height=5,
        )
        self.listbox.pack(fill="x")
        self.listbox.bind("<<ListboxSelect>>", self._on_list_select)
        self.listbox.bind("<Return>", lambda e: self._search())

        # ---- Tozalash tugmasi ----
        self.btn_clear = tk.Button(
            search_frame, text="✕  Tozalash",
            font=("Segoe UI", 9),
            bg=BG, fg=TEXT_MUTED,
            activebackground=BG,
            activeforeground=WARNING,
            relief="flat", cursor="hand2",
            command=self._clear
        )
        self.btn_clear.pack(anchor="e", pady=(6, 0))

        self._divider(self)

        # ---- Natija kartochkalari ----
        result_outer = tk.Frame(self, bg=BG)
        result_outer.pack(fill="both", expand=True, padx=30, pady=(0, 20))

        tk.Label(
            result_outer, text="📋  Ma'lumotlar",
            font=("Segoe UI", 13, "bold"),
            fg=TEXT_MUTED, bg=BG
        ).pack(anchor="w", pady=(0, 10))

        self.cards_frame = tk.Frame(result_outer, bg=BG)
        self.cards_frame.pack(fill="both", expand=True)

        self.fields = [
            ("🏛️",  "Poytaxt",       "poytaxt"),
            ("💰",  "Pul birligi",   "pul"),
            ("👥",  "Aholi soni",    "aholi"),
            ("🗣️",  "Davlat tili",   "til"),
            ("🗺️",  "Yer maydoni",   "maydon"),
        ]

        self.card_labels = {}
        for i, (icon, title, key) in enumerate(self.fields):
            row = i // 2
            col = i % 2
            card = self._make_card(self.cards_frame, icon, title, key)
            card.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")
            self.cards_frame.columnconfigure(col, weight=1)

        # 5-chi karta keng (yer maydoni)
        last_card = self._make_card(self.cards_frame, "🗺️", "Yer maydoni", "maydon", wide=True)
        last_card.grid(row=2, column=0, columnspan=2, padx=6, pady=6, sticky="nsew")

        # ── Natija label (xato/muvaffaqiyat) ──
        self.status_lbl = tk.Label(
            self, text="",
            font=("Segoe UI", 10),
            bg=BG, fg=TEXT_MUTED
        )
        self.status_lbl.pack(pady=(0, 12))

        # Boshlang'ich holat
        self._reset_cards()

    # ── Karta yaratish ────────────────────────────────────────────────────────
    def _make_card(self, parent, icon, title, key, wide=False):
        frame = tk.Frame(
            parent, bg=CARD_BG,
            highlightthickness=1,
            highlightbackground=BORDER,
            padx=16, pady=14
        )

        header_row = tk.Frame(frame, bg=CARD_BG)
        header_row.pack(fill="x")

        tk.Label(
            header_row, text=icon,
            font=("Segoe UI", 16),
            bg=CARD_BG, fg=ACCENT
        ).pack(side="left")

        tk.Label(
            header_row, text=f"  {title}",
            font=("Segoe UI", 10, "bold"),
            fg=TEXT_MUTED, bg=CARD_BG
        ).pack(side="left", pady=(2, 0))

        val_lbl = tk.Label(
            frame, text="—",
            font=("Segoe UI", 13, "bold"),
            fg=TEXT_MAIN, bg=CARD_BG,
            wraplength=260 if not wide else 560,
            justify="left"
        )
        val_lbl.pack(anchor="w", pady=(6, 0))

        # karta ni lug'atga saqlash (wide=True karta yer maydon, uni alohida saqlaymiz)
        if key not in self.card_labels:
            self.card_labels[key] = val_lbl
        else:
            # wide karta uchun almashtirish
            self.card_labels[key] = val_lbl

        return frame

    # ── Divider ───────────────────────────────────────────────────────────────
    def _divider(self, parent):
        tk.Frame(parent, bg=BORDER, height=1).pack(fill="x", padx=30, pady=12)

    # ── Autocomplete ──────────────────────────────────────────────────────────
    def _on_type(self, *args):
        text = self.entry_var.get().strip().lower()
        self.listbox.delete(0, "end")

        if not text:
            self.listbox_frame.pack_forget()
            return

        matches = [d for d in DAVLATLAR if text in d.lower()]
        if matches:
            for m in matches[:8]:
                self.listbox.insert("end", m)
            self.listbox_frame.pack(fill="x", pady=(2, 0))
        else:
            self.listbox_frame.pack_forget()

    def _on_list_select(self, event):
        sel = self.listbox.curselection()
        if sel:
            val = self.listbox.get(sel[0])
            self.entry_var.set(val)
            self.listbox_frame.pack_forget()
            self._search()

    # ── Qidirish ──────────────────────────────────────────────────────────────
    def _search(self):
        name = self.entry_var.get().strip()
        self.listbox_frame.pack_forget()

        if not name:
            self._set_status("⚠️  Iltimos, davlat nomini kiriting.", WARNING)
            return

        # Aniq yoki qisman moslik
        found_key = None
        for key in DAVLATLAR:
            if key.lower() == name.lower():
                found_key = key
                break
        if not found_key:
            for key in DAVLATLAR:
                if name.lower() in key.lower():
                    found_key = key
                    break

        if found_key:
            data = DAVLATLAR[found_key]
            self._fill_cards(data, found_key)
            self._set_status(f"✅  {found_key} haqida ma'lumot topildi.", SUCCESS)
        else:
            self._reset_cards()
            self._set_status(
                f"❌  '{name}' topilmadi. Boshqa nom sinab ko'ring.", "#f87171"
            )

    # ── Kartochkalarni to'ldirish ─────────────────────────────────────────────
    def _fill_cards(self, data, country_name):
        mapping = {
            "poytaxt": data["poytaxt"],
            "pul":     data["pul"],
            "aholi":   data["aholi"] + " kishi",
            "til":     data["til"],
            "maydon":  data["maydon"],
        }
        for key, val in mapping.items():
            lbl = self.card_labels.get(key)
            if lbl:
                lbl.config(text=val, fg=TEXT_MAIN)

        # Sarlavhani yangilash
        flag = data.get("bayroq", "🌍")
        self.title(f"{flag}  {country_name}  —  Davlat Ma'lumotlari")

    # ── Boshlang'ich holat ────────────────────────────────────────────────────
    def _reset_cards(self):
        for lbl in self.card_labels.values():
            lbl.config(text="—", fg=TEXT_MUTED)
        self.title("🌍 Davlat Ma'lumotlari")

    # ── Tozalash ─────────────────────────────────────────────────────────────
    def _clear(self):
        self.entry_var.set("")
        self.listbox_frame.pack_forget()
        self._reset_cards()
        self._set_status("", "")
        self.entry.focus()

    # ── Status xabar ─────────────────────────────────────────────────────────
    def _set_status(self, msg, color):
        self.status_lbl.config(text=msg, fg=color)


# ─── Ishga tushirish ──────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = DavlatApp()
    app.mainloop()
