# 🎨 AI Image Generator - Gratis Tanpa Batas

Aplikasi web untuk generate gambar menggunakan AI dengan berbagai style pilihan. **Gratis selamanya, tanpa login, tanpa batasan**.

## ✨ Fitur

- ✅ Generate gambar dari text prompt
- ✅ Upload gambar referensi (max 10 gambar)
- ✅ 7 pilihan style: Anime, Pixel Art, Watercolor, Realistic, Fanart, Painting, Minecraft
- ✅ Responsive design (Mobile, Tablet, Desktop)
- ✅ Real-time preview
- ✅ Download hasil gambar
- ✅ Gratis selamanya tanpa login

## 🚀 Quick Start

### Prerequisite
- Python 3.8+
- NVIDIA GPU (recommended) atau CPU

### Setup Lokal

```bash
# Clone repository
git clone https://github.com/ArzzTer/ai-image-generator-.git
cd ai-image-generator-

# Install Python dependencies
pip install -r requirements.txt

# Run aplikasi
python app.py
```

Akses di `http://localhost:7860`

### Deploy ke Hugging Face Spaces (RECOMMENDED - GRATIS SELAMANYA)

**Paling mudah! Tinggal copy-paste file dan tunggu.**

#### Langkah-langkah:

1. **Buat akun Hugging Face** (gratis)
   - https://huggingface.co/join

2. **Buat Space baru**
   - https://huggingface.co/spaces
   - Klik "Create new Space"
   - Isi form:
     ```
     Owner: Pilih akun Anda
     Space name: ai-image-generator
     License: MIT
     Space SDK: Docker
     Space Hardware: GPU (NVIDIA T4) - GRATIS!
     Visibility: Public
     ```

3. **Upload file ke Space**
   - Klik "Files and versions"
   - Upload:
     - `app.py`
     - `requirements.txt`
     - `Dockerfile`

4. **Tunggu Deploy Otomatis**
   - Hugging Face akan build & deploy (~10 menit)
   - Lihat status di bagian atas halaman

5. **Akses Aplikasi**
   - URL: `https://huggingface.co/spaces/USERNAME/ai-image-generator`
   - Bagikan ke siapa saja!
   - **Gratis selamanya!** 🎉

## 📱 Compatibility

✅ **Windows** | ✅ **macOS** | ✅ **Linux** | ✅ **Android** | ✅ **iPhone** | ✅ **iPad** | ✅ **Semua Browser**

## 🛠️ Tech Stack

- **Backend**: Python + Gradio (Web UI otomatis)
- **AI Model**: Stable Diffusion v1.5 (open source)
- **Hosting**: Hugging Face Spaces (gratis)
- **Framework**: Gradio (simple tapi powerful)

## 📝 Cara Pakai

### Tab 1: Text to Image
1. Masukkan **prompt** (deskripsi gambar)
2. Pilih **style** (7 pilihan)
3. Atur jumlah gambar (1-4)
4. Customize **steps** (quality) dan **guidance**
5. Klik "Generate Gambar"
6. Download hasil

### Tab 2: Image to Image
1. Upload **gambar referensi** (max 10)
2. Masukkan **prompt** (perubahan yang ingin dilakukan)
3. Pilih **style**
4. Atur **strength** (seberapa banyak perubahan)
5. Klik "Generate Gambar"
6. Download hasil

## 🎨 Style Tersedia

| Style | Deskripsi |
|-------|----------|
| **Anime** | Gaya anime/manga dengan warna vibrant |
| **Pixel Art** | Retro pixel art, video game style |
| **Watercolor** | Lukisan cat air dengan soft edges |
| **Realistic** | Fotorealistis, 4K, professional photography |
| **Fanart** | Digital fanart style, character illustration |
| **Painting** | Lukisan cat minyak, impressionist |
| **Minecraft** | Blocky voxel, minecraft texture |

## 💡 Tips Menggunakan

### Untuk hasil terbaik:
- **Prompt detail** → Hasil lebih sesuai harapan
  ```
  ❌ Bad: "cat"
  ✅ Good: "a cute orange cat with blue eyes, sitting on a couch, sunlight from window, cinematic lighting"
  ```

- **Gunakan style yang tepat** → Sesuaikan dengan mood
  ```
  Anime style → character, portrait
  Pixel art → retro, vintage
  Realistic → photo, landscape
  ```

- **Adjust parameters**:
  - **Steps** (20-50): Lebih tinggi = lebih detail tapi lebih lambat
  - **Guidance** (1-15): Lebih tinggi = lebih sesuai prompt tapi bisa unrealistic
  - **Strength** (Image2Image): Seberapa banyak mengubah dari gambar original

### Contoh Prompt Bagus:
```
✅ "a serene landscape with mountains, lake reflection, sunset, golden hour lighting, oil painting style"
✅ "anime girl, long black hair, confident expression, school uniform, detailed, high quality"
✅ "pixel art pixel mushroom house, forest background, retro video game style"
✅ "minecraft castle, intricate design, sunset, detailed blocks"
```

## 🔒 Privasi & Keamanan

- ✅ **Tidak perlu login** - Akses langsung
- ✅ **Tidak ada data yang disimpan** - Generate, download, selesai
- ✅ **Tidak ada API key eksternal** - Semua lokal
- ✅ **Benar-benar gratis selamanya** - Tanpa hidden cost
- ✅ **Open source** - Inspect kode sendiri
- ✅ **Privacy first** - Gambar tidak dikirim ke server third-party

## 📊 Spesifikasi Teknis

| Parameter | Value |
|-----------|-------|
| **AI Model** | Stable Diffusion v1.5 |
| **Resolution** | 512x512 pixels |
| **Max Batch** | 4 gambar per generate |
| **Device** | GPU (NVIDIA T4 di Hugging Face) |
| **Memory** | ~6GB VRAM |
| **Inference Time** | 30-120 detik/gambar |
| **Safety Checker** | Disabled (untuk creative freedom) |

## ⚡ Performance

### Lokal (NVIDIA RTX 3060+)
- First run: 2-3 menit (load model)
- Generate: 30-60 detik per gambar

### Hugging Face Spaces (T4 GPU)
- First run: 2-3 menit (load model)
- Generate: 1-2 menit per gambar
- Auto-sleep setelah 48 jam inaktif

## 🐛 Troubleshooting

### ❓ Generate sangat lambat
**Jawab**: Normal! GPU gratis memang lebih lambat.
- Pertama kali: load model ~2-3 menit
- Generate: ~1-2 menit per gambar
- Hubungan: Upgrade GPU atau tunggu aja 😄

### ❓ CUDA out of memory
**Solusi**:
```bash
# Edit app.py, ubah ke:
device = "cpu"  # Force CPU
```
Lebih lambat tapi work!

### ❓ Hasil gambar jelek/blur
**Solusi**:
1. Improve prompt (lebih spesifik dan detail)
2. Naikkan steps (20 → 40)
3. Naikkan guidance scale (7.5 → 10)
4. Coba style yang berbeda
5. Naikkan seed untuk variasi

### ❓ Model tidak download
**Solusi**:
```bash
# Buat folder models
mkdir models

# Run dengan cache directory
HF_HOME=./models python app.py
```

## 📦 File Structure

```
ai-image-generator-/
├── app.py                    # Main aplikasi (Gradio)
├── requirements.txt          # Python dependencies
├── Dockerfile                # Docker configuration
├── docker-compose.yml        # Docker compose
├── README.md                 # Dokumentasi
├── .gitignore               # Git ignore
└── deployment/              # Deployment guides
    ├── huggingface-spaces.md
    └── vercel.md
```

## 🚀 Advanced Deployment

### Docker (Local)
```bash
docker compose up --build
```

### Docker (Manual)
```bash
docker build -t ai-image-gen .
docker run --gpus all -p 7860:7860 ai-image-gen
```

### Python (Direct)
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt
python app.py
```

## 🔧 Kustomisasi

### Tambah Model Baru
```python
# Di app.py, ubah MODEL_ID:
MODEL_ID = "model-lain"
# Contoh: "runwayml/stable-diffusion-v1-5"
#         "stabilityai/stable-diffusion-2-1"
#         "OFA-Sys/model-animagine-xl-3.1"
```

### Tambah Style Baru
```python
style_prompts = {
    "Anime": "anime style, ...",
    "Custom": "your custom prompt here",
    # ...
}
```

### Ubah Default Parameter
```python
# Di bagian gradio interface:
steps_txt = gr.Slider(
    minimum=20,
    maximum=50,
    value=30,  # Ubah di sini
    step=5,
    label="Steps"
)
```

## 📄 License

**MIT License** - Gratis untuk penggunaan apapun (commercial, personal, research)

## 🤝 Kontribusi

1. Fork repository
2. Buat feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## ❓ FAQ

**Q: Berapa lama generate 1 gambar?**
A: ~1-2 menit dengan GPU gratis Hugging Face. Lokal dengan RTX 3060+ ~30 detik.

**Q: Apakah gratis selamanya?**
A: Ya! Hugging Face Spaces selamanya gratis (ada fair use policy tapi sangat generous).

**Q: Bisa generate NSFW?**
A: Safety checker sudah disabled untuk creative freedom.

**Q: Bisa private/hidden?**
A: Ya, saat membuat Space pilih "Private" di Hugging Face.

**Q: Bisa generate lebih dari 512x512?**
A: Bisa, tapi perlu edit app.py dan lebih banyak VRAM.

**Q: Model bisa diganti?**
A: Ya, edit MODEL_ID di app.py dengan model lain dari Hugging Face.

## 📞 Support

- 🐛 Issues: [GitHub Issues](https://github.com/ArzzTer/ai-image-generator-/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/ArzzTer/ai-image-generator-/discussions)
- 📧 Email: buka issue di repo

## 🙏 Credits

- **Stable Diffusion**: Stability AI
- **Gradio**: Hugging Face
- **Infrastructure**: Hugging Face Spaces

## 🎉 Terima kasih!

Semoga aplikasi ini bermanfaat. Jangan lupa beri ⭐ di GitHub!

---

**Made with ❤️ by ArzzTer**

[GitHub](https://github.com/ArzzTer/ai-image-generator-) | [Issues](https://github.com/ArzzTer/ai-image-generator-/issues)