# Game Voice Translator Overlay (TRSLT_RL_KYO_v1)

Overlay subtitle penerjemah suara sistem Windows berbasis WASAPI Loopback, SpeechRecognition (Google Web Speech API), dan `deep-translator` dengan antarmuka web/WebView2.

## Prasyarat

- Windows 10/11 (wajib untuk WASAPI Loopback dan `PyAudioWPatch`)
- Python 3.10 atau 3.11
- Koneksi internet untuk transkripsi STT dan penerjemahan

## Instalasi dan Menjalankan

```powershell
git clone https://github.com/IlhamXkyo/TRSLT_RL_KYO_v1.git
cd TRSLT_RL_KYO_v1
pip install -r requirements.txt
python server.py
```

Setelah server aktif, buka `http://127.0.0.1:8765/index.html` di peramban, atau jalankan `run.bat` di Windows. Untuk jendela desktop frameless WebView2, jalankan `python main.py`.

## Pengujian

```powershell
python -m unittest tests.test_translator_unit -v
```

Catatan: `tests/test_loopback.py` dan `tests/test_callback.py` adalah skrip diagnostik perangkat keras WASAPI interaktif, bukan unit test otomatis.

## Kontrol Widget

- Drag & Move: geser bilah atas widget.
- Corner Resize: tarik sudut kanan bawah widget.
- Kunci Posisi (`Alt + L`), Toggle Click-Through CSS (`Alt + C`), Bersihkan layar (`Alt + X`), Sembunyikan/Tampilkan (`Alt + T`).
- Drawer Pengaturan: 3 tema visual (Cute, Gaming HUD, Modern Glass), pilihan bahasa input (`auto`, `en`, `ja`, `ko`, `ru`, `zh`) dan target (`id`, `en`), transparansi, ukuran font, dan ambang RMS VAD.

## Batasan

- **Windows-only**: modul capture menggunakan `PyAudioWPatch` / WASAPI.
- **Click-through dan hotkey**: mode `Alt + C` saat ini menerapkan CSS `pointer-events: none`, bukan Win32 `WS_EX_TRANSPARENT`. Pintasan `Alt + C/L/T/X` hanya aktif saat jendela overlay sedang fokus.
- **Latensi nyata**: menunggu jeda hening 0,65 detik (`silence_limit`) ditambah durasi minimum audio 0,45 detik serta waktu respons HTTP ke Google STT dan layanan terjemahan (bukan `<350ms` end-to-end).
- **Keamanan lokal**: server mengikat ke `127.0.0.1:8765` dan hanya melayani berkas statis web (`index.html`, `styles.css`, `app.js`).
- **Riwayat git**: commit awal sebelumnya sempat menyertakan artefak PyInstaller `dist/` (~52 MB). Berkas tersebut sudah dihapus dari branch utama (`bfed0d5`), namun masih tersimpan di riwayat git lama.

## Lisensi

MIT License. Lihat [LICENSE](LICENSE).
