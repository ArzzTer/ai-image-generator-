# 💻 Setup Lokal (Windows, macOS, Linux)

## Requirements

### Minimum Spec
- Python 3.8+
- 8GB RAM minimum
- 10GB disk space (untuk model)
- CPU dengan 4+ cores

### Recommended (untuk kecepatan)
- **NVIDIA GPU** (RTX 2060 atau lebih baik)
- CUDA 11.8
- 16GB+ RAM
- 20GB SSD

## Installation

### Step 1: Clone Repository

```bash
git clone https://github.com/ArzzTer/ai-image-generator-.git
cd ai-image-generator-
```

### Step 2: Create Virtual Environment

#### Windows:
```batch
python -m venv venv
venv\Scripts\activate
```

#### macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

Jika pakai GPU (NVIDIA):
```bash
# Uninstall CPU torch dulu
pip uninstall torch -y

# Install CUDA version
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### Step 4: Run Application

```bash
python app.py
```

Output:
```
🎨 AI Image Generator - Initializing...
============================================================
Using device: cuda (atau cpu)
Loading models...
Models loaded successfully!

Application ready! Starting Gradio interface...

🌐 Access the app at: http://localhost:7860
```

### Step 5: Open Browser

Buka: http://localhost:7860

## Docker Setup (Opsional)

### Dengan Docker Compose (Recommended)

```bash
# Build dan run
docker compose up --build
```

Akses: http://localhost:7860

### Manual Docker

```bash
# Build image
docker build -t ai-image-gen .

# Run container (dengan GPU)
docker run --gpus all -p 7860:7860 ai-image-gen

# Run container (CPU only)
docker run -p 7860:7860 ai-image-gen
```

## Platform-Specific Setup

### Windows

1. Install Python 3.10 dari https://www.python.org/
2. Buka Command Prompt atau PowerShell
3. Navigate ke folder aplikasi
4. Ikuti langkah-langkah di atas

**Untuk GPU (NVIDIA):**
- Install NVIDIA Driver terbaru
- Install CUDA 11.8 Toolkit
- Install cuDNN

### macOS

```bash
# Install dengan Homebrew
brew install python@3.10
brew install git

# Clone dan setup
git clone https://github.com/ArzzTer/ai-image-generator-.git
cd ai-image-generator-

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

**Note:** macOS dengan Apple Silicon (M1/M2) butuh tensorflow-macos

### Linux (Ubuntu/Debian)

```bash
# Install dependencies
sudo apt-get update
sudo apt-get install python3-pip python3-venv git

# Clone dan setup
git clone https://github.com/ArzzTer/ai-image-generator-.git
cd ai-image-generator-

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

**Untuk GPU (NVIDIA):**
```bash
# Install NVIDIA driver
sudo ubuntu-drivers autoinstall

# Install CUDA
wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/cuda-ubuntu2204.pin
sudo mv cuda-ubuntu2204.pin /etc/apt/preferences.d/cuda-repository-pin-600
sudo apt-key adv --fetch-keys https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/3bf863cc.pub
sudo add-apt-repository "deb https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/ /"
sudo apt-get update
sudo apt-get install cuda-11-8
```

## Troubleshooting

### ModuleNotFoundError

```bash
# Pastikan virtual env ter-activate
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install ulang requirements
pip install -r requirements.txt
```

### CUDA out of memory

**Option 1: Gunakan CPU**
```python
# Di app.py, ubah:
device = "cpu"
```

**Option 2: Reduce batch size**
```python
# Kurangi jumlah gambar
num_images = 1
```

**Option 3: Reduce resolution**
```python
# Ubah di app.py:
height, width = 256, 256  # dari 512, 512
```

### GPU not detected

```bash
# Check NVIDIA GPU
nvidia-smi

# Jika tidak terdeteksi:
# 1. Install NVIDIA driver terbaru
# 2. Install CUDA 11.8
# 3. Reinstall torch dengan CUDA support

pip uninstall torch -y
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### Port 7860 already in use

```bash
# Edit app.py, ubah port:
demo.launch(
    server_port=7861  # Ubah ke port lain
)
```

### Model download error

```bash
# Set cache directory
export HF_HOME=./models
export TORCH_HOME=./models

python app.py
```

## Performance Tips

### Untuk kecepatan maksimal:

1. **Gunakan GPU NVIDIA** (~30 detik per gambar)
2. **Pakai SSD** (bukan HDD) untuk faster I/O
3. **Tutup aplikasi lain** untuk maximize VRAM
4. **Kurangi steps** jika ingin lebih cepat

### Untuk memory efficiency:

```python
# Di app.py, enable memory optimizations:
pipe.enable_attention_slicing()  # Reduce memory
pipe.enable_memory_efficient_attention()  # Faster
```

## Development

### Modify styles:

```python
# Edit style_prompts dict di app.py
style_prompts = {
    "Custom Style": "your prompt here",
    # ...
}
```

### Use different model:

```python
# Ubah MODEL_ID di app.py
MODEL_ID = "stabilityai/stable-diffusion-2-1"
# atau model lain dari Hugging Face
```

## Production Deployment

### Dengan Systemd (Linux)

Buat file `/etc/systemd/system/ai-gen.service`:

```ini
[Unit]
Description=AI Image Generator
After=network.target

[Service]
Type=simple
User=username
WorkingDirectory=/home/username/ai-image-generator-
Environment="PATH=/home/username/ai-image-generator-/venv/bin"
ExecStart=/home/username/ai-image-generator-/venv/bin/python app.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable dan start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable ai-gen
sudo systemctl start ai-gen
```

### Dengan Nginx (Reverse proxy)

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://localhost:7860;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Resources

- [Python Installation](https://www.python.org/downloads/)
- [Gradio Docs](https://gradio.app/)
- [PyTorch Installation](https://pytorch.org/)
- [CUDA Installation](https://developer.nvidia.com/cuda-toolkit)

---

**Happy generating locally! 🎨**