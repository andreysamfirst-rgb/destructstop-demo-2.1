# -*- coding: utf-8 -*-
"""
ДеструктСТОП! · Определение вида деструктивного поведения
Комплект материалов (ГУ ЯО ЦПОиПП «Ресурс», ЯГПУ им. К.Д. Ушинского)
"""
import tkinter as tk
from tkinter import font as tkfont

# ---------- ПАЛИТРА (снята с сайта и навигационных карт) ----------
BG, CARD = "#F0E4C8", "#FBF6EA"          # кремовый фон / светлые секции
DARK, YELLOW = "#2E2433", "#FCC657"      # шапка сайта / жёлтый слоган
TERRA, TERRA_HOVER = "#D05030", "#B04010"
TEAL, TEAL_SOFT, HOVER = "#60A090", "#DDEBE6", "#F3E8D0"
BORDER, TXT, MUT = "#D8CDB4", "#3A3430", "#7A6F62"
CRISIS, PILL_BG, GRAYBAR = "#B03050", "#F2EFE7", "#B9AE96"
ALARM_BG, ALARM_BR = "#FBEFE9", "#F0C4B4"

# ---------- ВИДЫ (названия 1:1 с сайтом) ----------
KINDS = [
    dict(name="Раннее проблемное поведение (5-8 лет)",
         subs=["Непослушание", "Школьные прогулы", "Ранние самовольные уходы"],
         color="#E8963C"),
    dict(name="Делинквентное (противоправное) поведение",
         subs=["Преступления против собственности", "Вандальное граффити",
               "Скулшутинг", "Антиэкстремизм, антитерроризм"],
         color="#5A8A4A"),
    dict(name="Аддиктивное (зависимое) поведение",
         subs=["Употребление ПАВ", "Компьютерная зависимость",
               "Интернет-зависимость", "Кибер-зависимость", "Пищевая зависимость"],
         color="#8A6FA8"),
    dict(name="Агрессивное поведение",
         subs=["Антибуллинг", "Кибербуллинг, кибермоббинг", "Агрессивность, жестокость"],
         color="#D05030"),
    dict(name="Аутоагрессивное поведение",
         subs=["Суицидальное поведение"], color="#B03050"),
    dict(name="Рискованное поведение",
         subs=["Зацепинг", "Экстремальные увлечения", "Опасное селфи",
               "Сексуальное рискованное поведение", "Половая неприкосновенность"],
         color="#E07050"),
    dict(name="Социально-психологическая дезадаптация",
         subs=["Конфликты", "Изоляция", "Неуспеваемость",
               "Вступление в маргинальные субкультуры",
               "Уходы, бродяжничество, попрошайничество"],
         color="#60A090"),
]
KIND_INDEX = {k["name"]: i for i, k in enumerate(KINDS)}
ALL_SUBS = {(k["name"], s) for k in KINDS for s in k["subs"]}

# ---------- МАРКЕРЫ ----------
# Каждая ячейка — ОДИН наблюдаемый признак / одна мини-ситуация (без ";" и без
# названий видов и подвидов). "w" — вклад в виды, "s" — на какие подвиды
# ситуативно указывает признак (для строки «Подвиды для уточнения»).
MARKERS = [
    {"t": "Резкие вспышки раздражения и гнева без видимой причины", "c": 0,
     "w": {"Агрессивное поведение": 3, "Делинквентное (противоправное) поведение": 1},
     "s": []},
    {"t": "Дерётся со сверстниками, жесток к животным", "c": 0,
     "w": {"Агрессивное поведение": 3, "Делинквентное (противоправное) поведение": 2},
     "s": [("Агрессивное поведение", "Агрессивность, жестокость")]},
    {"t": "Изо дня в день придумывает обидные клички и высмеивает одного и того же человека",
     "c": 0,
     "w": {"Агрессивное поведение": 3, "Социально-психологическая дезадаптация": 1},
     "s": [("Агрессивное поведение", "Антибуллинг")]},
    {"t": "Возвращается из школы с порванными вещами и синяками, отказывается идти на занятия",
     "c": 0,
     "w": {"Агрессивное поведение": 2, "Социально-психологическая дезадаптация": 2},
     "s": [("Агрессивное поведение", "Антибуллинг")]},
    {"t": "Получает в мессенджерах оскорбления и угрозы, его фото обсуждают и высмеивают в общем чате",
     "c": 0,
     "w": {"Агрессивное поведение": 2, "Социально-психологическая дезадаптация": 1},
     "s": [("Агрессивное поведение", "Кибербуллинг, кибермоббинг")]},
    {"t": "Постоянно ссорится с учителями и одноклассниками", "c": 0,
     "w": {"Социально-психологическая дезадаптация": 3, "Агрессивное поведение": 1},
     "s": [("Социально-психологическая дезадаптация", "Конфликты")]},
    {"t": "Замыкается в себе, перестаёт общаться с друзьями и близкими", "c": 0,
     "w": {"Социально-психологическая дезадаптация": 3, "Аутоагрессивное поведение": 2},
     "s": [("Социально-психологическая дезадаптация", "Изоляция")]},
    {"t": "Публикует тревожные посты и вступает в сообщества о смерти и страдании", "c": 0,
     "w": {"Аутоагрессивное поведение": 2, "Социально-психологическая дезадаптация": 2,
           "Делинквентное (противоправное) поведение": 1},
     "s": [("Аутоагрессивное поведение", "Суицидальное поведение"),
           ("Социально-психологическая дезадаптация", "Вступление в маргинальные субкультуры")]},
    {"t": "Говорит, что устал жить и всем будет лучше без него", "c": 1,
     "w": {"Аутоагрессивное поведение": 4},
     "s": [("Аутоагрессивное поведение", "Суицидальное поведение")]},
    {"t": "Носит одежду с длинными рукавами в жару, на руках следы порезов и ожогов", "c": 1,
     "w": {"Аутоагрессивное поведение": 4},
     "s": [("Аутоагрессивное поведение", "Суицидальное поведение")]},
    {"t": "Раздаёт любимые вещи и прощается с друзьями", "c": 1,
     "w": {"Аутоагрессивное поведение": 4},
     "s": [("Аутоагрессивное поведение", "Суицидальное поведение")]},
    {"t": "Забросил прежние увлечения, резко упала успеваемость", "c": 0,
     "w": {"Социально-психологическая дезадаптация": 3},
     "s": [("Социально-психологическая дезадаптация", "Неуспеваемость")]},
    {"t": "Регулярно прогуливает уроки без уважительной причины", "c": 0,
     "w": {"Социально-психологическая дезадаптация": 2,
           "Делинквентное (противоправное) поведение": 1,
           "Раннее проблемное поведение (5-8 лет)": 1},
     "s": [("Социально-психологическая дезадаптация", "Неуспеваемость"),
           ("Раннее проблемное поведение (5-8 лет)", "Школьные прогулы")]},
    {"t": "Уходит из дома на несколько дней, живёт у малознакомых людей", "c": 0,
     "w": {"Социально-психологическая дезадаптация": 3,
           "Делинквентное (противоправное) поведение": 2},
     "s": [("Социально-психологическая дезадаптация", "Уходы, бродяжничество, попрошайничество")]},
    {"t": "Тайком убегает из дома и не слушается взрослых (младший возраст)", "c": 0,
     "w": {"Раннее проблемное поведение (5-8 лет)": 4,
           "Социально-психологическая дезадаптация": 1},
     "s": [("Раннее проблемное поведение (5-8 лет)", "Ранние самовольные уходы"),
           ("Раннее проблемное поведение (5-8 лет)", "Непослушание")]},
    {"t": "Проводит время с компанией, о которой рассказывают плохие истории", "c": 0,
     "w": {"Делинквентное (противоправное) поведение": 2,
           "Социально-психологическая дезадаптация": 2},
     "s": [("Социально-психологическая дезадаптация", "Вступление в маргинальные субкультуры")]},
    {"t": "Носит атрибутику запрещённых движений и цитирует их лозунги", "c": 0,
     "w": {"Социально-психологическая дезадаптация": 2,
           "Делинквентное (противоправное) поведение": 2},
     "s": [("Социально-психологическая дезадаптация", "Вступление в маргинальные субкультуры"),
           ("Делинквентное (противоправное) поведение", "Антиэкстремизм, антитерроризм")]},
    {"t": "От него пахнет алкоголем или резкой химией, в карманах незнакомые таблетки и свёртки",
     "c": 0,
     "w": {"Аддиктивное (зависимое) поведение": 4},
     "s": [("Аддиктивное (зависимое) поведение", "Употребление ПАВ")]},
    {"t": "Подолгу изучает упаковки лекарств и расспрашивает про аптеки", "c": 0,
     "w": {"Аддиктивное (зависимое) поведение": 3, "Рискованное поведение": 1},
     "s": [("Аддиктивное (зависимое) поведение", "Употребление ПАВ")]},
    {"t": "Резко худеет или поправляется, прячет еду или отказывается от еды", "c": 0,
     "w": {"Аддиктивное (зависимое) поведение": 2,
           "Социально-психологическая дезадаптация": 1},
     "s": [("Аддиктивное (зависимое) поведение", "Пищевая зависимость")]},
    {"t": "Проводит за играми и экраном все свободные часы даже ночью", "c": 0,
     "w": {"Аддиктивное (зависимое) поведение": 3},
     "s": [("Аддиктивное (зависимое) поведение", "Компьютерная зависимость"),
           ("Аддиктивное (зависимое) поведение", "Интернет-зависимость")]},
    {"t": "Тревожится и злится, когда нет доступа к интернету", "c": 0,
     "w": {"Аддиктивное (зависимое) поведение": 2,
           "Социально-психологическая дезадаптация": 1},
     "s": [("Аддиктивное (зависимое) поведение", "Интернет-зависимость")]},
    {"t": "Рассказывает, как катался снаружи трамвая, и снимает такое видео на ходу", "c": 0,
     "w": {"Рискованное поведение": 4, "Делинквентное (противоправное) поведение": 1},
     "s": [("Рискованное поведение", "Зацепинг")]},
    {"t": "Выкладывает фото на краю крыши, на рельсах, с огнём — «для подписчиков»", "c": 0,
     "w": {"Рискованное поведение": 4},
     "s": [("Рискованное поведение", "Опасное селфи")]},
    {"t": "Ходит по заброшкам и крышам, возвращается со ссадинами и в грязной спецовке", "c": 0,
     "w": {"Рискованное поведение": 4},
     "s": [("Рискованное поведение", "Экстремальные увлечения")]},
    {"t": "Общается с незнакомыми взрослыми в сети и отправляет им личные фото", "c": 0,
     "w": {"Рискованное поведение": 3, "Социально-психологическая дезадаптация": 1},
     "s": [("Рискованное поведение", "Сексуальное рискованное поведение"),
           ("Рискованное поведение", "Половая неприкосновенность")]},
    {"t": "Крадёт чужие вещи и разрисовывает стены гаражей", "c": 0,
     "w": {"Делинквентное (противоправное) поведение": 4},
     "s": [("Делинквентное (противоправное) поведение", "Преступления против собственности"),
           ("Делинквентное (противоправное) поведение", "Вандальное граффити")]},
    {"t": "Постоянно меняет версии о том, где был, и они не совпадают с фактами", "c": 0,
     "w": {"Делинквентное (противоправное) поведение": 2,
           "Социально-психологическая дезадаптация": 1},
     "s": []},
    {"t": "Перестал следить за вещами и внешним видом", "c": 0,
     "w": {"Социально-психологическая дезадаптация": 2,
           "Аддиктивное (зависимое) поведение": 1},
     "s": []},
    {"t": "Рисует мрачные картинки с именами и угрозами", "c": 0,
     "w": {"Аутоагрессивное поведение": 2, "Агрессивное поведение": 1,
           "Социально-психологическая дезадаптация": 1},
     "s": [("Аутоагрессивное поведение", "Суицидальное поведение"),
           ("Делинквентное (противоправное) поведение", "Скулшутинг")]},
    {"t": "Внезапно сменил стиль одежды и носит тревожащую символику", "c": 0,
     "w": {"Социально-психологическая дезадаптация": 2,
           "Делинквентное (противоправное) поведение": 1},
     "s": [("Социально-психологическая дезадаптация", "Вступление в маргинальные субкультуры")]},
]
for i, m in enumerate(MARKERS):
    m["i"] = i
    m["w"] = {KIND_INDEX[k]: v for k, v in m["w"].items()}
    for kname, sub in m["s"]:
        assert kname in KIND_INDEX, kname
        assert (kname, sub) in ALL_SUBS, (kname, sub)

MAIN_THRESHOLD, PART_THRESHOLD, FULL_MARK = 40, 20, 4.0


def compute_scores(selected):
    n = len(selected)
    if n == 0:
        return [], []
    raw = [0] * len(KINDS)
    for i in selected:
        for k, w in MARKERS[i]["w"].items():
            raw[k] += w
    res = [(KINDS[k]["name"], round(100.0 * s / (FULL_MARK * n)))
           for k, s in enumerate(raw) if s > 0]
    res.sort(key=lambda t: (-t[1], t[0]))
    main = [r for r in res if r[1] >= MAIN_THRESHOLD]
    if not main and res:
        main = res[:2] if res[0][1] >= PART_THRESHOLD else res[:3]
    partial = [r for r in res[len(main):] if r[1] >= PART_THRESHOLD][:4]
    return main, partial


def pills_for(kind_name, selected):
    """Подвиды, на которые указывают именно выбранные маркеры этого вида.
    Если ни один выбранный маркер не указывает на подвид — показываются
    все подвиды карты (как раньше)."""
    ki = KIND_INDEX[kind_name]
    seen, items = set(), []
    for m in MARKERS:
        if m["i"] not in selected:
            continue
        w = m["w"].get(ki, 0)
        for kname, sub in m["s"]:
            if kname == kind_name and sub not in seen:
                seen.add(sub)
                items.append((w, sub))
    items.sort(key=lambda t: (-t[0], t[1]))
    return [s for _, s in items] or KINDS[ki]["subs"]


# ======================================================================
#                            ГРАФИЧЕСКАЯ ЧАСТЬ
# ======================================================================
class App:
    def __init__(self, root):
        self.root = root
        root.title("ДеструктСТОП! · Определение вида деструктивного поведения")
        root.geometry("1100x760")
        root.configure(bg=BG)
        root.minsize(560, 480)

        # --- состояние: все атрибуты создаются сразу, до первых анимаций ---
        self.selected = set()
        self._resize_job = None
        self._breath_job = None
        self._breath_on = False
        self._prog_job = None
        self._prog_w = 0.0
        self._prog_target = 0.0
        self._prog_full_w = 200
        self._pulse_job = None
        self._reveal_jobs = []
        self._cards = []
        self._marker_labels = []
        self._pill_specs = []

        # --- шрифты ---
        self.f_title = tkfont.Font(family="Segoe UI", size=20, weight="bold")
        self.f_slogan = tkfont.Font(family="Segoe UI", size=11, weight="bold")
        self.f_desc = tkfont.Font(family="Segoe UI", size=10)
        self.f_h = tkfont.Font(family="Segoe UI", size=15, weight="bold")
        self.f_note = tkfont.Font(family="Segoe UI", size=9)
        self.f_cnt = tkfont.Font(family="Segoe UI", size=10, weight="bold")
        self.f_mark = tkfont.Font(family="Segoe UI", size=10)
        self.f_mark_b = tkfont.Font(family="Segoe UI", size=10, weight="bold")
        self.f_kind = tkfont.Font(family="Segoe UI", size=13, weight="bold")
        self.f_small = tkfont.Font(family="Segoe UI", size=9, weight="bold")
        self.f_text = tkfont.Font(family="Segoe UI", size=10)
        self.f_pill = tkfont.Font(family="Segoe UI", size=9)
        self.f_btn = tkfont.Font(family="Segoe UI", size=11, weight="bold")

        self._build_header()
        self._build_body()
        self._build_section1()
        self._build_section2()
        self._build_footer()

        self.canvas.bind_all("<MouseWheel>", self._on_wheel)
        self.canvas.bind_all("<Button-4>", lambda e: self.canvas.yview_scroll(-1, "units"))
        self.canvas.bind_all("<Button-5>", lambda e: self.canvas.yview_scroll(1, "units"))
        self.root.bind("<Configure>", self._on_resize_soon)
        self._apply_layout()

    # ---------------- ШАПКА ----------------
    def _build_header(self):
        hdr = tk.Frame(self.root, bg=DARK)
        hdr.pack(fill="x")
        tk.Frame(hdr, bg=YELLOW, height=4).pack(fill="x", side="bottom")
        inner = tk.Frame(hdr, bg=DARK)
        inner.pack(fill="x", padx=26, pady=(18, 16))
        tk.Label(inner, bg=DARK, fg="#FFFFFF", font=self.f_title,
                 justify="left", anchor="w", wraplength=900,
                 text="ДеструктСТОП! · Определение вида деструктивного поведения"
                 ).pack(fill="x", anchor="w")
        tk.Label(inner, bg=DARK, fg=YELLOW, font=self.f_slogan, justify="left", anchor="w",
                 text="Останови деструкт! Созидай! Конструктив меняет реальность."
                 ).pack(fill="x", anchor="w", pady=(4, 6))
        self.lbl_header_desc = tk.Label(inner, bg=DARK, fg="#D9D2E0", font=self.f_desc,
                                        justify="left", anchor="w", wraplength=900,
                                        text=("Отметьте наблюдаемые признаки (маркеры) — и определитель "
                                              "подскажет, к какому виду деструктивного поведения они чаще "
                                              "всего относятся. Это скрининг, а не диагноз: результаты — "
                                              "ориентир для выбора навигационной карты и обращения "
                                              "к специалисту."))
        self.lbl_header_desc.pack(fill="x", anchor="w")

    # ---------------- ПРОКРУЧИВАЕМОЕ ТЕЛО ----------------
    def _build_body(self):
        holder = tk.Frame(self.root, bg=BG)
        holder.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(holder, bg=BG, highlightthickness=0, bd=0)
        self.vsb = tk.Scrollbar(holder, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.vsb.set)
        self.vsb.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.inner = tk.Frame(self.canvas, bg=BG)
        self._win = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
        self.inner.bind("<Configure>", lambda e:
                        self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", self._on_canvas_resize)

    def _on_canvas_resize(self, event):
        self.canvas.itemconfigure(self._win, width=event.width)
        self._prog_full_w = max(60, event.width - 2)
        self._draw_prog()

    def _on_wheel(self, event):
        self.canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")

    # ---------------- СЕКЦИЯ 1: МАРКЕРЫ ----------------
    def _build_section1(self):
        sec = tk.Frame(self.inner, bg=CARD, highlightthickness=1,
                       highlightbackground=BORDER)
        sec.pack(fill="x", padx=18, pady=(18, 12))
        tk.Label(sec, text="1. Отметьте маркеры", bg=CARD, fg=TXT,
                 font=self.f_h).pack(fill="x", anchor="w", padx=22, pady=(16, 2))
        tk.Label(sec, bg=CARD, fg=MUT, font=self.f_note, justify="left", anchor="w",
                 text="Можно выбрать любое количество. Чем больше отмечено — тем точнее результат."
                 ).pack(fill="x", padx=22)
        self.bar = tk.Canvas(sec, height=8, bg="#E7DCC0", highlightthickness=0, bd=0)
        self.bar.pack(fill="x", padx=22, pady=(8, 4))
        cnt_row = tk.Frame(sec, bg=CARD)
        cnt_row.pack(fill="x", padx=22, pady=(0, 10))
        tk.Label(cnt_row, bg=CARD, fg=TXT, font=self.f_cnt,
                 text="Выбрано маркеров:").pack(side="left")
        self.lbl_cnt = tk.Label(cnt_row, bg=CARD, fg=TERRA, font=self.f_cnt, text="0")
        self.lbl_cnt.pack(side="left", padx=(6, 0))
        self.grid_frame = tk.Frame(sec, bg=CARD)
        self.grid_frame.pack(fill="x", padx=16, pady=(2, 16))
        for m in MARKERS:
            card = self._make_marker_card(self.grid_frame, m)
            self._cards.append(card)

    def _make_marker_card(self, parent, m):
        card = tk.Frame(parent, bg="#FFFFFF", highlightthickness=1,
                        highlightbackground=BORDER, cursor="hand2")
        cv = tk.Canvas(card, width=22, height=22, highlightthickness=0, bd=0,
                       bg="#FFFFFF", cursor="hand2")
        cv.pack(side="left", padx=(12, 8), pady=10)
        m["cv"] = cv
        crisis = bool(m["c"])
        lbl = tk.Label(card, bg="#FFFFFF", justify="left", anchor="w", wraplength=260,
                       fg=CRISIS if crisis else TXT,
                       font=self.f_mark_b if crisis else self.f_mark,
                       text=m["t"], cursor="hand2")
        lbl.pack(side="left", fill="x", expand=True, padx=(0, 8), pady=(0, 2))
        m["lbl"] = lbl
        for wdg in (card, cv, lbl):
            wdg.bind("<Enter>", lambda e, mm=m: self._on_enter(mm), add="+")
            wdg.bind("<Leave>", lambda e, mm=m: self._on_leave(mm), add="+")
            wdg.bind("<Button-1>", lambda e, mm=m: self._toggle(mm), add="+")
        self._marker_labels.append(lbl)
        self._draw_check(m)
        return card

    def _paint(self, m, color):
        for wdg in (m["card"], m["cv"], m["lbl"]):
            wdg.configure(bg=color)

    def _card_color(self, m):
        return TEAL_SOFT if m["i"] in self.selected else "#FFFFFF"

    def _on_enter(self, m):
        self._paint(m, HOVER if m["i"] not in self.selected else TEAL_SOFT)

    def _on_leave(self, m):
        self._paint(m, self._card_color(m))

    def _draw_check(self, m):
        cv = m["cv"]
        cv.delete("all")
        if m["i"] in self.selected:
            cv.create_rectangle(0, 0, 22, 22, fill=TEAL, outline=TEAL)
            cv.create_line(5, 11, 9, 15, fill="#FFFFFF", width=2, capstyle="round")
            cv.create_line(9, 15, 17, 6, fill="#FFFFFF", width=2, capstyle="round")
        else:
            cv.create_rectangle(1, 1, 21, 21, fill="#FFFFFF", outline=BORDER, width=1)

    def _toggle(self, m):
        if m["i"] in self.selected:
            self.selected.discard(m["i"])
            self._paint(m, HOVER)
        else:
            self.selected.add(m["i"])
            self._paint(m, TEAL_SOFT)
            if m["c"]:
                self._pulse_crisis()
            else:
                self._pulse_counter()
        self._draw_check(m)
        self._update_state()

    # ---------------- СЕКЦИЯ 2: РЕЗУЛЬТАТ ----------------
    def _build_section2(self):
        sec = tk.Frame(self.inner, bg=CARD, highlightthickness=1,
                       highlightbackground=BORDER)
        sec.pack(fill="x", padx=18, pady=(0, 12))
        tk.Label(sec, text="2. Узнайте предполагаемый вид деструкта", bg=CARD, fg=TXT,
                 font=self.f_h).pack(fill="x", anchor="w", padx=22, pady=(16, 6))
        row = tk.Frame(sec, bg=CARD)
        row.pack(fill="x", padx=22, pady=(0, 4))
        self.btn_go = tk.Label(row, bg="#C9BFA8", fg="#8A8070", padx=18, pady=10,
                               font=self.f_btn, cursor="hand2",
                               text="Узнать предполагаемый вид деструктивного поведения")
        self.btn_go.pack(side="left")
        self.btn_go.bind("<Button-1>", lambda e: self._show_results())
        self.btn_go.bind("<Enter>", lambda e: self._btn_hover(True))
        self.btn_go.bind("<Leave>", lambda e: self._btn_hover(False))
        self.btn_reset = tk.Label(row, bg="#FFFFFF", fg=TERRA, padx=18, pady=10,
                                  font=self.f_btn, cursor="hand2",
                                  highlightthickness=1, highlightbackground=TERRA,
                                  text="Сбросить")
        self.btn_reset.pack(side="left", padx=(12, 0))
        self.btn_reset.bind("<Button-1>", lambda e: self._reset())
        self.btn_reset.bind("<Enter>", lambda e: self.btn_reset.configure(bg="#FBEDE7"))
        self.btn_reset.bind("<Leave>", lambda e: self.btn_reset.configure(bg="#FFFFFF"))
        self.lbl_status = tk.Label(sec, bg=CARD, fg=MUT, font=self.f_note,
                                   justify="left", anchor="w",
                                   text="Пока не выбран ни один маркер.")
        self.lbl_status.pack(fill="x", padx=22, pady=(6, 8))
        self.alarm_frame = tk.Frame(sec, bg=ALARM_BG, highlightthickness=1,
                                    highlightbackground=ALARM_BR)
        self.alarm_lbl = tk.Label(self.alarm_frame, bg=ALARM_BG, fg="#8A3A28",
                                  font=self.f_note, justify="left", anchor="w",
                                  wraplength=620,
                                  text=("⚠️ Среди выбранных маркеров есть признаки риска для жизни и "
                                        "здоровья (суицидальные высказывания, самоповреждение). В этом "
                                        "случае не ждите «точного определения» — обратитесь за помощью "
                                        "сразу: детский телефон доверия 8-800-2000-122 (бесплатно, "
                                        "круглосуточно), телефон ГУ ЯО ЦПОиПП «Ресурс» (4852) 72-95-00 — "
                                        "запись на бесплатную консультацию."))
        self.alarm_lbl.pack(fill="x", padx=14, pady=10)
        self.results_inner = tk.Frame(sec, bg=CARD)
        self.results_inner.pack(fill="x", padx=22, pady=(0, 14))

    def _build_footer(self):
        tk.Label(self.inner, bg=BG, fg=MUT, font=self.f_note, justify="center",
                 text=("Определитель основан на комплекте материалов «ДеструктСТОП!» "
                       "(ГУ ЯО ЦПОиПП «Ресурс», ЯГПУ им. К.Д. Ушинского).\n"
                       "Результат носит ориентировочный характер и не заменяет диагностику "
                       "специалиста.")).pack(fill="x", pady=(14, 18))

    # ---------------- АНИМАЦИИ ----------------
    def _pulse_counter(self):
        self.f_cnt.configure(size=13)
        if self._pulse_job:
            self.root.after_cancel(self._pulse_job)
        self._pulse_job = self.root.after(170, lambda: (
            self.f_cnt.configure(size=10), setattr(self, "_pulse_job", None)))

    def _pulse_crisis(self):
        if self._pulse_job:
            self.root.after_cancel(self._pulse_job)
            self._pulse_job = None
        self.f_cnt.configure(size=13)
        self.lbl_cnt.configure(fg=CRISIS)
        seq = [TERRA, CRISIS, TERRA, CRISIS]

        def run(idx):
            if idx >= len(seq):
                self.f_cnt.configure(size=10)
                self.lbl_cnt.configure(
                    fg=CRISIS if any(MARKERS[i]["c"] for i in self.selected) else TERRA)
                self._pulse_job = None
                return
            self.lbl_cnt.configure(fg=seq[idx])
            self._pulse_job = self.root.after(150, lambda: run(idx + 1))
        run(0)

    def _breath_tick(self):
        self._breath_on = not self._breath_on
        if not self.selected:
            self._breath_job = None
            return
        self.btn_go.configure(bg="#DE6A4C" if self._breath_on else TERRA)
        self._breath_job = self.root.after(700, self._breath_tick)

    def _btn_hover(self, over):
        if not self.selected:
            return
        self.btn_go.configure(bg=TERRA_HOVER if over else TERRA)

    # ---------------- СОСТОЯНИЕ / ПРОГРЕСС ----------------
    def _update_state(self):
        n = len(self.selected)
        self.lbl_cnt.configure(text=str(n))
        if any(MARKERS[i]["c"] for i in self.selected):
            self.alarm_frame.pack(fill="x", padx=22, pady=(0, 8),
                                  before=self.results_inner)
        elif self.alarm_frame.winfo_manager():
            self.alarm_frame.pack_forget()
        if n:
            self.btn_go.configure(bg=TERRA, fg="#FFFFFF")
            if self._breath_job is None:
                self._breath_job = self.root.after(400, self._breath_tick)
        else:
            self.btn_go.configure(bg="#C9BFA8", fg="#8A8070")
            if self._breath_job:
                self.root.after_cancel(self._breath_job)
                self._breath_job = None
        self._prog_target = min(1.0, n / 10.0)
        if self._prog_job:
            self.root.after_cancel(self._prog_job)
        self._prog_job = self.root.after(16, self._prog_tick)

    def _prog_tick(self):
        diff = self._prog_target - self._prog_w
        self._prog_w = (self._prog_target if abs(diff) < 0.01
                        else self._prog_w + diff * 0.25)
        self._draw_prog()
        self._prog_job = (None if self._prog_w == self._prog_target
                          else self.root.after(16, self._prog_tick))

    def _draw_prog(self):
        self.bar.delete("all")
        w = int(self._prog_full_w * self._prog_w)
        if w > 0:
            self.bar.create_rectangle(0, 0, w, int(self.bar["height"]),
                                      fill=TEAL, outline=TEAL)

    def _reset(self):
        self.selected.clear()
        for m in MARKERS:
            self._draw_check(m)
            self._paint(m, "#FFFFFF")
        for j in self._reveal_jobs:
            self.root.after_cancel(j)
        self._reveal_jobs = []
        for w in self.results_inner.winfo_children():
            w.destroy()
        self._pill_specs = []
        self.lbl_status.configure(text="Пока не выбран ни один маркер.", fg=MUT)
        self._update_state()

    # ---------------- РЕЗУЛЬТАТ ----------------
    def _show_results(self):
        if not self.selected:
            return
        for j in self._reveal_jobs:
            self.root.after_cancel(j)
        self._reveal_jobs = []
        for w in self.results_inner.winfo_children():
            w.destroy()
        self._pill_specs = []
        main, partial = compute_scores(self.selected)
        self.lbl_status.configure(
            text="Наиболее вероятные виды деструкций по выбранным маркерам:", fg=TXT)
        if any(MARKERS[i]["c"] for i in self.selected):
            self.alarm_frame.pack(fill="x", padx=22, pady=(0, 8),
                                  before=self.results_inner)
        for name, pct in main:
            self._make_result_card(name, pct, main=True)
        if partial:
            tk.Label(self.results_inner, bg=CARD, fg=MUT, font=self.f_note,
                     justify="left", anchor="w",
                     text="Также частично совпадают:").pack(fill="x", anchor="w",
                                                            pady=(10, 4))
            for name, pct in partial:
                self._make_result_card(name, pct, main=False)
        self.root.update_idletasks()
        self.canvas.yview_moveto(1.0)

    def _make_result_card(self, kind_name, pct, main):
        kind = KINDS[KIND_INDEX[kind_name]]
        card = tk.Frame(self.results_inner, bg="#FFFFFF", highlightthickness=1,
                        highlightbackground=BORDER)
        card.pack(fill="x", pady=(0 if main else 2, 10))
        tk.Frame(card, bg=kind["color"] if main else GRAYBAR, width=6
                 ).pack(side="left", fill="y")
        body = tk.Frame(card, bg="#FFFFFF")
        body.pack(side="left", fill="x", expand=True)
        head = tk.Frame(body, bg="#FFFFFF")
        head.pack(fill="x", padx=16, pady=(10, 2))
        tk.Label(head, bg="#FFFFFF", fg=kind["color"] if main else TXT,
                 font=self.f_kind, justify="left", anchor="w", wraplength=540,
                 text=kind_name).pack(side="left", anchor="w")
        if main:
            tk.Label(head, bg="#FFFFFF", fg=kind["color"], font=self.f_small,
                     text="Совпадение по маркерам: %d%%" % pct).pack(side="right")
        subs = pills_for(kind_name, self.selected)
        pills = tk.Frame(body, bg="#FFFFFF")
        pills.pack(fill="x", padx=16, pady=(4, 2))
        tk.Label(pills, bg="#FFFFFF", fg=TXT, font=self.f_small,
                 justify="left", anchor="w",
                 text="Подвиды для уточнения:").pack(fill="x", anchor="w")
        pill_row = tk.Frame(pills, bg="#FFFFFF")
        pill_row.pack(fill="x", pady=(4, 0))
        pf = [tk.Label(pill_row, bg=PILL_BG, fg="#5A5347", font=self.f_pill,
                       padx=10, pady=4, text=sub) for sub in subs]
        self._pill_specs.append((pill_row, pf))
        tk.Label(body, bg="#FFFFFF", fg=MUT if not main else kind["color"],
                 font=self.f_text, justify="left", anchor="w", wraplength=540,
                 text="→ Перейдите к навигационной карте «%s»" % kind_name
                 ).pack(fill="x", padx=16, pady=(4, 12))
        delay = 60 + len(self._reveal_jobs) * 130
        self._reveal_jobs.append(
            self.root.after(delay, lambda c=card: self._flash_card(c)))
        card.configure(bg=BG)

    def _flash_card(self, card):
        if not card.winfo_exists():
            return
        cur = card["bg"]
        if cur == "#FFFFFF":
            return
        card.configure(bg=_mix(cur, "#FFFFFF", 0.45))
        self._reveal_jobs.append(self.root.after(45, lambda: self._flash_card(card)))

    # ---------------- АДАПТИВНОСТЬ ----------------
    def _on_resize_soon(self, event):
        if event.widget is not self.root:
            return
        if self._resize_job:
            self.root.after_cancel(self._resize_job)
        self._resize_job = self.root.after(250, self._apply_layout)

    def _apply_layout(self):
        self._resize_job = None
        w = self.root.winfo_width()
        if w < 200:
            return
        cols = 3 if w >= 980 else (2 if w >= 660 else 1)
        colw = max(200, int((w - 90) / cols) - 14)
        for i, card in enumerate(self._cards):
            card.grid(row=i // cols, column=i % cols, sticky="nsew", padx=4, pady=4)
            self._marker_labels[i].configure(wraplength=colw - 66)
        for c in range(cols):
            self.grid_frame.columnconfigure(c, weight=1)
        self.lbl_header_desc.configure(wraplength=max(280, w - 90))
        self.alarm_lbl.configure(wraplength=max(280, w - 130))
        for row, pf in self._pill_specs:
            if not row.winfo_exists():
                continue
            pcols = max(1, (w - 130) // 210)
            for j, p in enumerate(pf):
                p.grid(row=j // pcols, column=j % pcols, sticky="w", padx=3, pady=3)
            for c in range(pcols):
                row.columnconfigure(c, weight=1)


def _mix(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(int(x + (y - x) * t) for x, y in zip(a, b))


def main():
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
