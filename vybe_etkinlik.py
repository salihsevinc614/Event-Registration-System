"""
╔══════════════════════════════════════════════════════╗
║         VYBE — Konser & Etkinlik Bilet Sistemi       ║
║  Sınıflar: Katilimci, Etkinlik, Bilet                ║
║  Ben bu uygulamayı OOP prensipleriyle yazdım.        ║
╚══════════════════════════════════════════════════════╝
"""

import sys
import uuid
from datetime import datetime
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit, QTableWidget, QTableWidgetItem,
    QTabWidget, QMessageBox, QDateTimeEdit, QSpinBox, QFrame,
    QHeaderView, QTextEdit, QComboBox, QScrollArea, QGraphicsDropShadowEffect
)
from PyQt5.QtCore import Qt, QDateTime, QTimer, QPropertyAnimation, QRect, QEasingCurve, QPoint
from PyQt5.QtGui import (QFont, QColor, QPainter, QLinearGradient, QBrush,
                          QPen, QRadialGradient, QConicalGradient, QPainterPath,
                          QPixmap, QFontDatabase, QPolygon)


# ══════════════════════════════════════════════
#  VERİ SINIFLARI — Uygulamanın çatısı bunlar
# ══════════════════════════════════════════════

class Katilimci:
    """Bileti alan kişiyi temsil ediyorum."""
    def __init__(self, ad: str, email: str):
        self.katilimci_id = str(uuid.uuid4())[:8].upper()
        self.ad   = ad
        self.email = email

    def to_dict(self) -> dict:
        # Kişiyi sözlüğe çeviriyorum
        return {"id": self.katilimci_id, "ad": self.ad, "email": self.email}


class Etkinlik:
    """Bir konserin tüm bilgilerini tutuyorum."""
    def __init__(self, ad: str, sanatci: str, tarih: str, mekan: str, kapasite: int, fiyat: float = 0):
        self.etkinlik_id  = str(uuid.uuid4())[:8].upper()
        self.ad           = ad
        self.sanatci      = sanatci
        self.tarih        = tarih
        self.mekan        = mekan
        self.kapasite     = kapasite
        self.fiyat        = fiyat
        self.katilimcilar: list = []   # Kayıtlı kişileri listede saklıyorum

    def katilimci_ekle(self, k: Katilimci) -> bool:
        """Kişiyi ekleyebiliyorsam True, doluysa False döndürüyorum."""
        if len(self.katilimcilar) >= self.kapasite:
            return False
        for mevcut in self.katilimcilar:
            if mevcut.email == k.email:
                return False          # Aynı e-posta ile iki kez girilemez
        self.katilimcilar.append(k)
        return True

    def doluluk(self) -> float:
        if self.kapasite == 0:
            return 0.0
        return (len(self.katilimcilar) / self.kapasite) * 100

    def bos_koltuk(self) -> int:
        return self.kapasite - len(self.katilimcilar)


class Bilet:
    """Etkinlik ile katılımcıyı birleştiren belgeyim."""
    tum_biletler: dict = {}   # Tüm biletleri bir sözlükte saklıyorum

    def __init__(self, etkinlik: Etkinlik, katilimci: Katilimci):
        self.bilet_id        = f"VB-{str(uuid.uuid4())[:6].upper()}"
        self.etkinlik        = etkinlik
        self.katilimci       = katilimci
        self.olusturma       = datetime.now().strftime("%d.%m.%Y %H:%M")

    def bilet_olustur(self) -> bool:
        """Bileti sisteme kaydediyorum ve etkinliğe katılımcı ekliyorum."""
        if self.etkinlik.katilimci_ekle(self.katilimci):
            Bilet.tum_biletler[self.bilet_id] = self
            return True
        return False

    def yazdir(self) -> str:
        return (
            f"🎫  {self.bilet_id}\n"
            f"🎤  {self.etkinlik.sanatci} — {self.etkinlik.ad}\n"
            f"📍  {self.etkinlik.mekan}  |  {self.etkinlik.tarih}\n"
            f"👤  {self.katilimci.ad}  ({self.katilimci.email})\n"
            f"🕐  Oluşturuldu: {self.olusturma}"
        )


class VeriDepo:
    """Uygulamanın tüm verisini merkezi olarak yönetiyorum."""
    def __init__(self):
        self.etkinlikler: list = []
        self._demo_yukle()

    def _demo_yukle(self):
        """Başlangıçta dünyaca ünlü sanatçıların etkinliklerini ekliyorum."""
        demo = [
            ("THE WEEKND: AFTER HOURS TOUR", "The Weeknd",   "12.07.2025 21:00", "Türk Telekom Stadyumu",  500, 2500),
            ("BILLIE EILISH: HIT ME HARD",   "Billie Eilish","19.07.2025 20:00", "Volkswagen Arena",       350, 1800),
            ("TAYLOR SWIFT: ERAS TOUR",      "Taylor Swift", "03.08.2025 19:30", "Atatürk Olimpiyat Stad.", 800, 3200),
            ("DOJA CAT: SCARLET TOUR",       "Doja Cat",     "15.08.2025 22:00", "KüçükÇiftlik Park",      400, 1500),
            ("POST MALONE: F-1 TRILLION",    "Post Malone",  "28.08.2025 21:00", "Zorlu PSM",              300, 2000),
            ("SZA: SOS TOUR",                "SZA",          "05.09.2025 20:30", "Harbiye Açıkhava",       250, 1700),
        ]
        for ad, sanatci, tarih, mekan, kap, fiyat in demo:
            e = Etkinlik(ad, sanatci, tarih, mekan, kap, fiyat)
            self.etkinlikler.append(e)

        # Demo bilet satışları
        demo_katilimcilar = [
            ("Ayşe Kaya", "ayse@mail.com"),
            ("Mehmet Demir", "mehmet@mail.com"),
            ("Selin Arslan", "selin@mail.com"),
        ]
        for i, (ad, email) in enumerate(demo_katilimcilar):
            k = Katilimci(ad, email)
            b = Bilet(self.etkinlikler[i % len(self.etkinlikler)], k)
            b.bilet_olustur()

    def rapor(self) -> str:
        """Tüm etkinlikler için detaylı rapor üretiyorum."""
        r = "━" * 52 + "\n"
        r += "       🎤  VYBE — ETKİNLİK RAPORU\n"
        r += "━" * 52 + "\n\n"
        toplam_satilan = 0
        toplam_ciro = 0.0
        for e in self.etkinlikler:
            r += f"  ★  {e.sanatci}\n"
            r += f"     {e.ad}\n"
            r += f"     📍 {e.mekan}  |  {e.tarih}\n"
            r += f"     🎟️  {len(e.katilimcilar)}/{e.kapasite} bilet  |  "
            r += f"%{e.doluluk():.1f} dolu  |  ₺{e.fiyat:,.0f}\n"
            ciro = len(e.katilimcilar) * e.fiyat
            r += f"     💰 Ciro: ₺{ciro:,.0f}\n"
            toplam_satilan += len(e.katilimcilar)
            toplam_ciro += ciro
            r += "\n"
        r += "━" * 52 + "\n"
        r += f"  TOPLAM SATILAN BİLET : {toplam_satilan}\n"
        r += f"  TOPLAM CİRO          : ₺{toplam_ciro:,.0f}\n"
        r += f"  TOPLAM BİLET KODU   : {len(Bilet.tum_biletler)}\n"
        r += "━" * 52
        return r


# ══════════════════════════════════════════════
#  ÖZEL WIDGET — Animasyonlu arka plan tuvali
# ══════════════════════════════════════════════

class NeonArkaplan(QWidget):
    """Titreşen neon ışık efektleri çiziyorum."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.faz = 0.0
        self.parcaciklar = [
            {"x": 0.1, "y": 0.2, "r": 180, "renk": QColor(255, 0, 150, 18)},
            {"x": 0.85,"y": 0.1, "r": 220, "renk": QColor(0, 200, 255, 15)},
            {"x": 0.5, "y": 0.7, "r": 260, "renk": QColor(150, 0, 255, 12)},
            {"x": 0.2, "y": 0.85,"r": 200, "renk": QColor(255, 100, 0, 14)},
            {"x": 0.75,"y": 0.6, "r": 190, "renk": QColor(0, 255, 150, 12)},
        ]
        # Her 60ms'de animasyonu ilerleten zamanlayıcı
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._adim)
        self.timer.start(60)

    def _adim(self):
        self.faz += 0.012
        self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        # Koyu arka zemin
        p.fillRect(self.rect(), QColor("#080010"))

        import math
        # Neon ışık daireleri
        for i, d in enumerate(self.parcaciklar):
            salinti = math.sin(self.faz + i * 1.3) * 0.04
            cx = int((d["x"] + salinti) * self.width())
            cy = int((d["y"] + math.cos(self.faz * 0.7 + i) * 0.03) * self.height())
            r  = int(d["r"] * (1 + math.sin(self.faz * 0.5 + i) * 0.08))
            grad = QRadialGradient(cx, cy, r)
            c = QColor(d["renk"])
            grad.setColorAt(0, c)
            grad.setColorAt(1, QColor(0, 0, 0, 0))
            p.setBrush(QBrush(grad))
            p.setPen(Qt.NoPen)
            p.drawEllipse(cx - r, cy - r, r * 2, r * 2)

        # Izgara çizgileri — festival sahne hissi
        p.setPen(QPen(QColor(255, 255, 255, 6), 1))
        for x in range(0, self.width(), 60):
            p.drawLine(x, 0, x, self.height())
        for y in range(0, self.height(), 60):
            p.drawLine(0, y, self.width(), y)

        # Üst kısım için gradient overlay (okunabilirlik)
        ov = QLinearGradient(0, 0, 0, 120)
        ov.setColorAt(0, QColor(8, 0, 16, 200))
        ov.setColorAt(1, QColor(8, 0, 16, 0))
        p.setBrush(QBrush(ov))
        p.setPen(Qt.NoPen)
        p.drawRect(0, 0, self.width(), 120)


# ══════════════════════════════════════════════
#  ÖZEL WIDGET — Stat kartı
# ══════════════════════════════════════════════

class GlowKart(QFrame):
    """Parlayan kenarlıklı istatistik kartı."""
    def __init__(self, baslik, deger, renk="#FF0096", ikon="", parent=None):
        super().__init__(parent)
        self.renk = renk
        self.setMinimumHeight(100)
        self.setAttribute(Qt.WA_TranslucentBackground)

        lay = QVBoxLayout(self)
        lay.setContentsMargins(18, 14, 18, 14)

        self.lbl_ikon = QLabel(ikon)
        self.lbl_ikon.setStyleSheet("font-size:22px; background:transparent; border:none;")
        self.lbl_val  = QLabel(str(deger))
        self.lbl_val.setStyleSheet(f"font-size:26px; font-weight:900; color:{renk}; background:transparent; border:none; letter-spacing:1px;")
        self.lbl_bas  = QLabel(baslik)
        self.lbl_bas.setStyleSheet("font-size:10px; color:rgba(255,255,255,0.5); background:transparent; border:none; letter-spacing:2px; text-transform:uppercase;")

        lay.addWidget(self.lbl_ikon)
        lay.addWidget(self.lbl_val)
        lay.addWidget(self.lbl_bas)

        # Glow gölge efekti
        glow = QGraphicsDropShadowEffect(self)
        glow.setColor(QColor(renk))
        glow.setBlurRadius(25)
        glow.setOffset(0, 0)
        self.setGraphicsEffect(glow)

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        # Yarı saydam arka plan
        p.setBrush(QBrush(QColor(255, 255, 255, 12)))
        p.setPen(QPen(QColor(self.renk), 1.5))
        p.drawRoundedRect(self.rect().adjusted(1, 1, -1, -1), 12, 12)

    def guncelle(self, deger):
        self.lbl_val.setText(str(deger))


# ══════════════════════════════════════════════
#  ANA PENCERE
# ══════════════════════════════════════════════

# Renk değişkenlerini burada tanımlıyorum
C_BG      = "#080010"
C_PANEL   = "rgba(15, 5, 30, 220)"
C_PINK    = "#FF0096"
C_CYAN    = "#00E5FF"
C_PURPLE  = "#9D00FF"
C_GOLD    = "#FFD700"
C_GREEN   = "#00FF9F"
C_TEXT    = "#F0E6FF"
C_DIM     = "rgba(240,230,255,0.45)"
C_BORDER  = "rgba(255,0,150,0.25)"

GENEL_STIL = f"""
* {{
    font-family: 'Segoe UI', 'Ubuntu', sans-serif;
    color: {C_TEXT};
}}
QWidget {{ background: transparent; }}
QMainWindow {{ background: {C_BG}; }}

/* Tab çubuğu */
QTabWidget::pane {{
    border: 1px solid rgba(255,0,150,0.3);
    background: rgba(10,0,20,0.85);
    border-radius: 14px;
}}
QTabBar::tab {{
    background: rgba(255,255,255,0.06);
    color: rgba(240,230,255,0.55);
    padding: 11px 28px;
    border-radius: 10px 10px 0 0;
    margin-right: 4px;
    font-weight: 800;
    font-size: 12px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}}
QTabBar::tab:selected {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 {C_PINK}, stop:1 {C_PURPLE});
    color: white;
}}
QTabBar::tab:hover:!selected {{
    background: rgba(255,0,150,0.18);
    color: {C_PINK};
}}

/* Giriş alanları */
QLineEdit, QSpinBox, QDoubleSpinBox, QDateTimeEdit {{
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,0,150,0.35);
    border-radius: 9px;
    padding: 9px 14px;
    color: {C_TEXT};
    font-size: 13px;
    selection-background-color: {C_PINK};
}}
QLineEdit:focus, QSpinBox:focus, QDateTimeEdit:focus {{
    border: 1.5px solid {C_PINK};
    background: rgba(255,0,150,0.08);
}}
QLineEdit::placeholder {{ color: rgba(240,230,255,0.3); }}

/* Butonlar */
QPushButton {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 {C_PINK}, stop:1 {C_PURPLE});
    color: white;
    border: none;
    border-radius: 10px;
    padding: 11px 24px;
    font-weight: 800;
    font-size: 13px;
    letter-spacing: 1px;
}}
QPushButton:hover {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 #FF40B8, stop:1 #BB44FF);
}}
QPushButton:pressed {{ padding: 13px 22px 9px 26px; }}
QPushButton#btnCyan {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 {C_CYAN}, stop:1 #0088CC);
    color: #001020;
    font-weight: 900;
}}
QPushButton#btnCyan:hover {{
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
        stop:0 #40EEFF, stop:1 #22AAEE);
}}

/* Combo */
QComboBox {{
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,0,150,0.35);
    border-radius: 9px;
    padding: 9px 14px;
    color: {C_TEXT};
    font-size: 13px;
}}
QComboBox::drop-down {{ border: none; width: 24px; }}
QComboBox QAbstractItemView {{
    background: #120025;
    border: 1px solid rgba(255,0,150,0.4);
    color: {C_TEXT};
    selection-background-color: {C_PINK};
}}

/* Tablo */
QTableWidget {{
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,0,150,0.2);
    border-radius: 12px;
    gridline-color: rgba(255,255,255,0.06);
    font-size: 12px;
    color: {C_TEXT};
}}
QTableWidget::item {{ padding: 8px 12px; border: none; }}
QTableWidget::item:selected {{
    background: rgba(255,0,150,0.3);
    color: white;
}}
QHeaderView::section {{
    background: rgba(255,0,150,0.15);
    color: {C_PINK};
    padding: 9px 12px;
    border: none;
    border-bottom: 2px solid {C_PINK};
    font-weight: 800;
    font-size: 11px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}}

/* Metin alanı */
QTextEdit {{
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(157,0,255,0.4);
    border-radius: 12px;
    padding: 14px;
    color: {C_TEXT};
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 12px;
    line-height: 1.6;
}}

/* Kaydırma çubuğu */
QScrollBar:vertical {{
    background: rgba(255,255,255,0.04);
    width: 6px;
    border-radius: 3px;
}}
QScrollBar::handle:vertical {{
    background: rgba(255,0,150,0.5);
    border-radius: 3px;
}}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}
"""


def form_label(metin: str) -> QLabel:
    """Tutarlı form etiketi oluşturuyorum."""
    lbl = QLabel(metin)
    lbl.setStyleSheet(
        f"color:{C_DIM}; font-size:10px; font-weight:800; "
        f"letter-spacing:2px; text-transform:uppercase; background:transparent; border:none;"
    )
    return lbl


def panel_frame() -> QFrame:
    """Yarı saydam panel çerçevesi döndürüyorum."""
    f = QFrame()
    f.setStyleSheet(
        "QFrame { background: rgba(15,5,35,0.88); "
        "border: 1px solid rgba(255,0,150,0.22); border-radius: 14px; }"
    )
    return f


class VybeApp(QMainWindow):
    def __init__(self, veri: VeriDepo):
        super().__init__()
        self.veri = veri
        self.setWindowTitle("VYBE  ·  Konser & Etkinlik")
        self.resize(1120, 730)
        self._ui_kur()
        self._tablolari_guncelle()

    def _ui_kur(self):
        # Neon arka planı en alta koyuyorum
        self.arkaplan = NeonArkaplan(self)
        self.arkaplan.setGeometry(0, 0, 2000, 2000)
        self.arkaplan.lower()

        # Ana içerik widget'ı
        merkez = QWidget(self)
        self.setCentralWidget(merkez)
        merkez.setAttribute(Qt.WA_TranslucentBackground)
        ana = QVBoxLayout(merkez)
        ana.setContentsMargins(24, 18, 24, 18)
        ana.setSpacing(16)

        # ── Başlık ──
        ust = QHBoxLayout()
        logo = QLabel("VYBE")
        logo.setStyleSheet(
            f"font-size:38px; font-weight:900; color:{C_PINK}; "
            f"letter-spacing:8px; background:transparent; border:none;"
        )
        # Glow ekle
        g = QGraphicsDropShadowEffect()
        g.setColor(QColor(C_PINK)); g.setBlurRadius(30); g.setOffset(0, 0)
        logo.setGraphicsEffect(g)

        tagline = QLabel("KONSER  ·  FESTIVAL  ·  ETKİNLİK")
        tagline.setStyleSheet(
            f"font-size:10px; font-weight:700; color:{C_CYAN}; "
            f"letter-spacing:3px; background:transparent; border:none;"
        )
        logo_blok = QVBoxLayout()
        logo_blok.setSpacing(2)
        logo_blok.addWidget(logo)
        logo_blok.addWidget(tagline)
        ust.addLayout(logo_blok)
        ust.addStretch()

        # Saat göstergesi
        self.saat_lbl = QLabel()
        self.saat_lbl.setStyleSheet(
            f"font-size:13px; font-weight:700; color:{C_GOLD}; "
            f"background:transparent; border:none; letter-spacing:1px;"
        )
        self._saati_guncelle()
        saat_timer = QTimer(self)
        saat_timer.timeout.connect(self._saati_guncelle)
        saat_timer.start(1000)
        ust.addWidget(self.saat_lbl)
        ana.addLayout(ust)

        # ── Stat kartları ──
        self.sk_etkinlik  = GlowKart("TOPLAM ETKİNLİK",  0, C_PINK,   "🎤")
        self.sk_katilimci = GlowKart("TOPLAM KAYITLI",   0, C_CYAN,   "👥")
        self.sk_bilet     = GlowKart("SATILAN BİLET",    0, C_GOLD,   "🎫")
        self.sk_ciro      = GlowKart("TOPLAM CİRO",      "₺0", C_GREEN,"💰")
        sk_lay = QHBoxLayout()
        sk_lay.setSpacing(12)
        for k in [self.sk_etkinlik, self.sk_katilimci, self.sk_bilet, self.sk_ciro]:
            sk_lay.addWidget(k)
        ana.addLayout(sk_lay)

        # ── Tab widget ──
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet(GENEL_STIL)
        self.tabs.addTab(self._etkinlik_tab(), "🎤  ETKİNLİKLER")
        self.tabs.addTab(self._bilet_tab(),    "🎫  BİLET AL")
        self.tabs.addTab(self._rapor_tab(),    "📊  RAPOR")
        ana.addWidget(self.tabs)

        self._stat_guncelle()

    # ── ETKİNLİK SEKMESI ─────────────────────────

    def _etkinlik_tab(self) -> QWidget:
        w = QWidget()
        w.setAttribute(Qt.WA_TranslucentBackground)
        lay = QHBoxLayout(w)
        lay.setContentsMargins(10, 10, 10, 10)
        lay.setSpacing(14)

        # Form paneli
        form = panel_frame()
        form.setMaximumWidth(300)
        fl = QVBoxLayout(form)
        fl.setContentsMargins(20, 20, 20, 20)
        fl.setSpacing(10)

        ekle_lbl = QLabel("YENİ ETKİNLİK")
        ekle_lbl.setStyleSheet(
            f"font-size:14px; font-weight:900; color:{C_PINK}; "
            f"letter-spacing:3px; background:transparent; border:none;"
        )
        fl.addWidget(ekle_lbl)
        fl.addSpacing(4)

        self.e_ad      = QLineEdit(); self.e_ad.setPlaceholderText("Etkinlik adı…")
        self.e_sanatci = QLineEdit(); self.e_sanatci.setPlaceholderText("Sanatçı adı…")
        self.e_tarih   = QDateTimeEdit(QDateTime.currentDateTime())
        self.e_tarih.setDisplayFormat("dd.MM.yyyy HH:mm")
        self.e_tarih.setCalendarPopup(True)
        self.e_mekan   = QLineEdit(); self.e_mekan.setPlaceholderText("Mekan…")
        self.e_kap     = QSpinBox(); self.e_kap.setRange(1, 99999); self.e_kap.setValue(500)
        self.e_fiyat   = QSpinBox(); self.e_fiyat.setRange(0, 99999); self.e_fiyat.setValue(1000); self.e_fiyat.setPrefix("₺")

        for lbl, widget in [
            ("ETKİNLİK ADI", self.e_ad),
            ("SANATÇI", self.e_sanatci),
            ("TARİH & SAAT", self.e_tarih),
            ("MEKAN", self.e_mekan),
            ("KAPASİTE", self.e_kap),
            ("BİLET FİYATI", self.e_fiyat),
        ]:
            fl.addWidget(form_label(lbl))
            fl.addWidget(widget)

        fl.addStretch()
        btn = QPushButton("✦  ETKİNLİK OLUŞTUR")
        btn.clicked.connect(self._etkinlik_ekle)
        fl.addWidget(btn)
        lay.addWidget(form)

        # Tablo paneli
        tablo_p = panel_frame()
        tl = QVBoxLayout(tablo_p)
        tl.setContentsMargins(14, 14, 14, 14)

        liste_lbl = QLabel("ETKİNLİK LİSTESİ")
        liste_lbl.setStyleSheet(
            f"font-size:13px; font-weight:900; color:{C_TEXT}; "
            f"letter-spacing:2px; background:transparent; border:none;"
        )
        tl.addWidget(liste_lbl)

        self.etk_tablo = QTableWidget(0, 7)
        self.etk_tablo.setHorizontalHeaderLabels(
            ["ID", "SANATÇI", "ETKİNLİK", "TARİH", "MEKAN", "KAYITLI / KAP.", "DOLULUK"]
        )
        self.etk_tablo.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        self.etk_tablo.setSelectionBehavior(QTableWidget.SelectRows)
        self.etk_tablo.setEditTriggers(QTableWidget.NoEditTriggers)
        self.etk_tablo.verticalHeader().setVisible(False)
        self.etk_tablo.setAlternatingRowColors(False)
        tl.addWidget(self.etk_tablo)
        lay.addWidget(tablo_p)
        return w

    # ── BİLET SEKMESI ─────────────────────────────

    def _bilet_tab(self) -> QWidget:
        w = QWidget()
        w.setAttribute(Qt.WA_TranslucentBackground)
        lay = QHBoxLayout(w)
        lay.setContentsMargins(10, 10, 10, 10)
        lay.setSpacing(14)

        # Form
        form = panel_frame()
        form.setMaximumWidth(300)
        fl = QVBoxLayout(form)
        fl.setContentsMargins(20, 20, 20, 20)
        fl.setSpacing(10)

        kayit_lbl = QLabel("BİLET AL")
        kayit_lbl.setStyleSheet(
            f"font-size:14px; font-weight:900; color:{C_CYAN}; "
            f"letter-spacing:3px; background:transparent; border:none;"
        )
        fl.addWidget(kayit_lbl)
        fl.addSpacing(4)

        self.b_ad    = QLineEdit(); self.b_ad.setPlaceholderText("Ad Soyad…")
        self.b_email = QLineEdit(); self.b_email.setPlaceholderText("E-posta…")
        self.b_combo = QComboBox()

        for lbl, widget in [
            ("AD SOYAD", self.b_ad),
            ("E-POSTA", self.b_email),
            ("ETKİNLİK SEÇ", self.b_combo),
        ]:
            fl.addWidget(form_label(lbl))
            fl.addWidget(widget)

        fl.addStretch()
        btn = QPushButton("🎫  BİLET OLUŞTUR")
        btn.setObjectName("btnCyan")
        btn.clicked.connect(self._bilet_al)
        fl.addWidget(btn)
        lay.addWidget(form)

        # Sağ: bilet göster + tüm biletler
        sag = QVBoxLayout()
        sag.setSpacing(12)

        # Son bilet kutusu
        bilet_p = panel_frame()
        bilet_p.setMinimumHeight(160)
        bl = QVBoxLayout(bilet_p)
        bl.setContentsMargins(18, 14, 18, 14)
        bl.addWidget(form_label("SON OLUŞTURULAN BİLET"))
        self.bilet_goster = QTextEdit()
        self.bilet_goster.setReadOnly(True)
        self.bilet_goster.setMaximumHeight(130)
        self.bilet_goster.setPlaceholderText("Bilet bilgisi burada görünecek…")
        bl.addWidget(self.bilet_goster)
        sag.addWidget(bilet_p)

        # Tüm biletler tablosu
        tablo_p = panel_frame()
        tl = QVBoxLayout(tablo_p)
        tl.setContentsMargins(14, 14, 14, 14)
        tl.addWidget(form_label("TÜM BİLETLER"))

        self.bilet_tablo = QTableWidget(0, 5)
        self.bilet_tablo.setHorizontalHeaderLabels(["BİLET NO", "ETKİNLİK", "SANATÇI", "KATILIMCI", "TARİH"])
        self.bilet_tablo.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.bilet_tablo.setEditTriggers(QTableWidget.NoEditTriggers)
        self.bilet_tablo.verticalHeader().setVisible(False)
        tl.addWidget(self.bilet_tablo)
        sag.addWidget(tablo_p)
        lay.addLayout(sag)
        return w

    # ── RAPOR SEKMESI ─────────────────────────────

    def _rapor_tab(self) -> QWidget:
        w = QWidget()
        w.setAttribute(Qt.WA_TranslucentBackground)
        lay = QVBoxLayout(w)
        lay.setContentsMargins(10, 10, 10, 10)

        ust = QHBoxLayout()
        ust.addWidget(form_label("ETKİNLİK KATILIM RAPORU"))
        ust.addStretch()
        btn = QPushButton("↻  YENİLE")
        btn.setMaximumWidth(110)
        btn.clicked.connect(self._rapor_guncelle)
        ust.addWidget(btn)
        lay.addLayout(ust)

        self.rapor_text = QTextEdit()
        self.rapor_text.setReadOnly(True)
        lay.addWidget(self.rapor_text)
        self._rapor_guncelle()
        return w

    # ── MANTIK ────────────────────────────────────

    def _etkinlik_ekle(self):
        ad = self.e_ad.text().strip()
        sanatci = self.e_sanatci.text().strip()
        if not ad or not sanatci:
            QMessageBox.warning(self, "Uyarı", "Etkinlik adı ve sanatçı zorunlu!")
            return
        tarih  = self.e_tarih.dateTime().toString("dd.MM.yyyy HH:mm")
        mekan  = self.e_mekan.text().strip() or "Belirlenmedi"
        kap    = self.e_kap.value()
        fiyat  = self.e_fiyat.value()
        e = Etkinlik(ad, sanatci, tarih, mekan, kap, fiyat)
        self.veri.etkinlikler.append(e)
        self.e_ad.clear(); self.e_sanatci.clear(); self.e_mekan.clear()
        self._tablolari_guncelle()
        QMessageBox.information(self, "✅", f"'{sanatci}' etkinliği oluşturuldu!")

    def _bilet_al(self):
        ad    = self.b_ad.text().strip()
        email = self.b_email.text().strip()
        if not ad or not email:
            QMessageBox.warning(self, "Uyarı", "Ad ve e-posta zorunlu!")
            return
        idx = self.b_combo.currentIndex()
        if idx < 0 or idx >= len(self.veri.etkinlikler):
            QMessageBox.warning(self, "Uyarı", "Bir etkinlik seç!")
            return
        etkinlik   = self.veri.etkinlikler[idx]
        katilimci  = Katilimci(ad, email)
        bilet      = Bilet(etkinlik, katilimci)
        if bilet.bilet_olustur():
            self.bilet_goster.setText(bilet.yazdir())
            self.b_ad.clear(); self.b_email.clear()
            self._tablolari_guncelle()
        else:
            QMessageBox.warning(self, "Hata", "Kayıt yapılamadı!\nKapasite dolmuş veya e-posta zaten kayıtlı.")

    def _tablolari_guncelle(self):
        # Etkinlik tablosunu dolduruyorum
        self.etk_tablo.setRowCount(0)
        for e in self.veri.etkinlikler:
            r = self.etk_tablo.rowCount()
            self.etk_tablo.insertRow(r)
            doluluk_renk = C_GREEN if e.doluluk() < 75 else C_PINK
            items = [
                (e.etkinlik_id, C_DIM),
                (e.sanatci, C_CYAN),
                (e.ad, C_TEXT),
                (e.tarih, C_GOLD),
                (e.mekan, C_TEXT),
                (f"{len(e.katilimcilar)} / {e.kapasite}", C_TEXT),
                (f"%{e.doluluk():.0f}", doluluk_renk),
            ]
            for col, (val, renk) in enumerate(items):
                it = QTableWidgetItem(val)
                it.setForeground(QColor(renk))
                self.etk_tablo.setItem(r, col, it)

        # Bilet combo'sunu güncelliyorum
        self.b_combo.clear()
        for e in self.veri.etkinlikler:
            self.b_combo.addItem(f"{e.sanatci} — {e.ad}  ({e.bos_koltuk()} boş)")

        # Bilet tablosunu dolduruyorum
        self.bilet_tablo.setRowCount(0)
        for bid, b in Bilet.tum_biletler.items():
            r = self.bilet_tablo.rowCount()
            self.bilet_tablo.insertRow(r)
            items = [
                (bid, C_GOLD),
                (b.etkinlik.ad, C_TEXT),
                (b.etkinlik.sanatci, C_CYAN),
                (b.katilimci.ad, C_TEXT),
                (b.olusturma, C_DIM),
            ]
            for col, (val, renk) in enumerate(items):
                it = QTableWidgetItem(val)
                it.setForeground(QColor(renk))
                self.bilet_tablo.setItem(r, col, it)

        self._stat_guncelle()

    def _stat_guncelle(self):
        toplam_k = sum(len(e.katilimcilar) for e in self.veri.etkinlikler)
        toplam_ciro = sum(len(e.katilimcilar) * e.fiyat for e in self.veri.etkinlikler)
        self.sk_etkinlik.guncelle(len(self.veri.etkinlikler))
        self.sk_katilimci.guncelle(toplam_k)
        self.sk_bilet.guncelle(len(Bilet.tum_biletler))
        self.sk_ciro.guncelle(f"₺{toplam_ciro:,.0f}")

    def _rapor_guncelle(self):
        self.rapor_text.setText(self.veri.rapor())
        self._tablolari_guncelle()

    def _saati_guncelle(self):
        self.saat_lbl.setText(datetime.now().strftime("%A, %d %B %Y  ·  %H:%M:%S"))

    def resizeEvent(self, e):
        # Pencere büyüyünce arka planı da büyütüyorum
        self.arkaplan.setGeometry(0, 0, self.width(), self.height())
        super().resizeEvent(e)


# ──────────────────────────────────────────────

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(GENEL_STIL)
    veri = VeriDepo()
    pencere = VybeApp(veri)
    pencere.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
