import os
import sys
import webview

def kaynak_yolu(dosya_adi):
    taban = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(taban, dosya_adi)

html_yolu = kaynak_yolu("zirve-4x4.html")
kayit_klasoru = os.path.join(os.path.expanduser("~"), ".zirve4x4")
os.makedirs(kayit_klasoru, exist_ok=True)

webview.create_window(
    "ZİRVE 4x4",
    url=html_yolu,
    width=1280,
    height=720,
    min_size=(800, 500)
)
webview.start(private_mode=False, storage_path=kayit_klasoru)