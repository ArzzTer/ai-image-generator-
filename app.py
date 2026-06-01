import gradio as gr
import torch
from diffusers import StableDiffusionPipeline, StableDiffusionImg2ImgPipeline
from PIL import Image
import numpy as np
import os
from typing import Optional, List, Tuple
import warnings

warnings.filterwarnings('ignore')

# Set device
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")
if device == "cuda":
    print(f"GPU: {torch.cuda.get_device_name(0)}")

# Model configurations
MODEL_ID = "runwayml/stable-diffusion-v1-5"

# Cache directory
os.makedirs("models", exist_ok=True)

# Style prompts library
style_prompts = {
    "Anime": "anime style, high quality, detailed, vibrant colors, manga art, expressive eyes",
    "Pixel Art": "pixel art style, 8-bit, retro, pixelated, video game style, low poly 3D",
    "Watercolor": "watercolor painting style, artistic, soft edges, flowing colors, watercolor texture, dreamy",
    "Realistic": "photorealistic, 4k, highly detailed, professional photography, sharp focus, cinematic lighting, HDR",
    "Fanart": "fanart style, digital art, character illustration, detailed anime style artwork, beautiful composition",
    "Painting": "oil painting style, impressionist, artistic brush strokes, canvas texture, fine art, museum quality",
    "Minecraft": "minecraft style, blocky, cubic, voxel art, low poly, minecraft texture, 8-bit aesthetic"
}

class ImageGenerator:
    """Main image generation class using Stable Diffusion"""
    
    def __init__(self):
        print("[INFO] Loading Stable Diffusion models...")
        try:
            # Load text-to-image pipeline
            self.pipe_txt2img = StableDiffusionPipeline.from_pretrained(
                MODEL_ID,
                torch_dtype=torch.float32 if device == "cpu" else torch.float16,
                safety_checker=None,  # Disable safety checker for creative freedom
                cache_dir="models",
                local_files_only=False
            ).to(device)
            
            # Load image-to-image pipeline
            self.pipe_img2img = StableDiffusionImg2ImgPipeline.from_pretrained(
                MODEL_ID,
                torch_dtype=torch.float32 if device == "cpu" else torch.float16,
                safety_checker=None,
                cache_dir="models",
                local_files_only=False
            ).to(device)
            
            # Enable memory optimization
            self.pipe_txt2img.enable_attention_slicing()
            self.pipe_img2img.enable_attention_slicing()
            
            print("[INFO] Models loaded successfully!")
            
        except Exception as e:
            print(f"[ERROR] Failed to load models: {e}")
            raise
    
    def generate_from_text(
        self,
        prompt: str,
        style: str = "Anime",
        num_images: int = 1,
        steps: int = 30,
        guidance_scale: float = 7.5,
        seed: int = -1
    ) -> List[Image.Image]:
        """
        Generate images from text prompt
        
        Args:
            prompt: Text description of image to generate
            style: Selected style from the dropdown
            num_images: Number of images to generate (1-4)
            steps: Number of inference steps (higher = better quality but slower)
            guidance_scale: How strongly to follow the prompt (1-15)
            seed: Random seed for reproducibility (-1 = random)
        
        Returns:
            List of generated PIL Images
        """
        
        if not prompt.strip():
            raise ValueError("❌ Prompt tidak boleh kosong!")
        
        # Combine prompt with style
        if style and style != "None":
            full_prompt = f"{prompt}, {style_prompts.get(style, '')}"
        else:
            full_prompt = prompt
        
        # Set seed for reproducibility
        if seed == -1:
            seed = int(torch.randint(0, 2**32, (1,)).item())
        
        generator = torch.Generator(device=device).manual_seed(seed)
        
        print(f"[INFO] Generating {num_images} image(s) from prompt: {full_prompt[:80]}...")
        print(f"[INFO] Parameters: steps={steps}, guidance={guidance_scale}, seed={seed}")
        
        try:
            with torch.no_grad():
                images = self.pipe_txt2img(
                    prompt=full_prompt,
                    num_inference_steps=int(steps),
                    guidance_scale=float(guidance_scale),
                    generator=generator,
                    num_images_per_prompt=int(num_images),
                    height=512,
                    width=512
                ).images
            
            print(f"[INFO] Generation complete! Generated {len(images)} image(s)")
            return images
        
        except Exception as e:
            print(f"[ERROR] Generation failed: {e}")
            raise
    
    def generate_from_image(
        self,
        prompt: str,
        image: Image.Image,
        style: str = "Anime",
        strength: float = 0.75,
        steps: int = 30,
        guidance_scale: float = 7.5,
        seed: int = -1
    ) -> Image.Image:
        """
        Generate image based on uploaded image (img2img)
        
        Args:
            prompt: Text description of desired changes
            image: Input image to transform
            style: Selected style
            strength: How much to change the image (0-1, higher = more change)
            steps: Number of inference steps
            guidance_scale: How strongly to follow the prompt
            seed: Random seed for reproducibility
        
        Returns:
            Generated PIL Image
        """
        
        if not prompt.strip():
            raise ValueError("❌ Prompt tidak boleh kosong!")
        
        if image is None:
            raise ValueError("❌ Pilih gambar referensi terlebih dahulu!")
        
        # Resize image to 512x512
        image = image.convert('RGB').resize((512, 512))
        
        # Combine prompt with style
        if style and style != "None":
            full_prompt = f"{prompt}, {style_prompts.get(style, '')}"
        else:
            full_prompt = prompt
        
        # Set seed
        if seed == -1:
            seed = int(torch.randint(0, 2**32, (1,)).item())
        
        generator = torch.Generator(device=device).manual_seed(seed)
        
        print(f"[INFO] Generating from image with prompt: {full_prompt[:80]}...")
        print(f"[INFO] Parameters: strength={strength}, steps={steps}, guidance={guidance_scale}, seed={seed}")
        
        try:
            with torch.no_grad():
                result = self.pipe_img2img(
                    prompt=full_prompt,
                    image=image,
                    strength=float(strength),
                    num_inference_steps=int(steps),
                    guidance_scale=float(guidance_scale),
                    generator=generator,
                    height=512,
                    width=512
                ).images[0]
            
            print("[INFO] Generation complete!")
            return result
        
        except Exception as e:
            print(f"[ERROR] Generation failed: {e}")
            raise

# Initialize generator
print("\n" + "="*60)
print("🎨 AI Image Generator - Initializing...")
print("="*60)

try:
    generator = ImageGenerator()
    print("\n✅ Application ready! Starting Gradio interface...\n")
except Exception as e:
    print(f"\n❌ Failed to initialize: {e}")
    print("\nTroubleshooting:")
    print("1. Check if VRAM is sufficient (6GB+)")
    print("2. Try setting device = 'cpu' in app.py")
    print("3. Check internet connection (for model download)")
    exit(1)

# Gradio Interface Functions
def text_to_image(
    prompt: str,
    style: str,
    num_images: int,
    steps: int,
    guidance: float
) -> Tuple[Optional[Image.Image], str]:
    """
    Callback function for text-to-image tab
    """
    try:
        if not prompt.strip():
            return None, "❌ Masukkan prompt terlebih dahulu!"
        
        images = generator.generate_from_text(
            prompt=prompt,
            style=style,
            num_images=min(int(num_images), 4),
            steps=int(steps),
            guidance_scale=float(guidance)
        )
        
        # Combine images into grid if multiple
        if len(images) > 1:
            grid = Image.new('RGB', (512 * len(images), 512))
            for idx, img in enumerate(images):
                grid.paste(img, (idx * 512, 0))
            return grid, f"✅ Berhasil generate {len(images)} gambar!"
        else:
            return images[0], "✅ Berhasil generate gambar!"
    
    except Exception as e:
        error_msg = str(e)
        print(f"Error in text_to_image: {error_msg}")
        return None, f"❌ Error: {error_msg}"

def image_to_image(
    prompt: str,
    reference_image,
    style: str,
    strength: float,
    steps: int,
    guidance: float
) -> Tuple[Optional[Image.Image], str]:
    """
    Callback function for image-to-image tab
    """
    try:
        if not prompt.strip():
            return None, "❌ Masukkan prompt terlebih dahulu!"
        
        if reference_image is None:
            return None, "❌ Upload gambar referensi terlebih dahulu!"
        
        result = generator.generate_from_image(
            prompt=prompt,
            image=reference_image,
            style=style,
            strength=float(strength),
            steps=int(steps),
            guidance_scale=float(guidance)
        )
        
        return result, "✅ Berhasil generate gambar!"
    
    except Exception as e:
        error_msg = str(e)
        print(f"Error in image_to_image: {error_msg}")
        return None, f"❌ Error: {error_msg}"

# Create Gradio interface with custom theme
with gr.Blocks(
    title="🎨 AI Image Generator - Gratis Tanpa Batas",
    theme=gr.themes.Soft(
        primary_hue="indigo",
        secondary_hue="purple"
    ),
    css=".container { max-width: 1200px; }"
) as demo:
    
    # Header
    gr.Markdown("""
    # 🎨 AI Image Generator - Gratis Tanpa Batas!
    
    **Buat gambar impian Anda dengan AI!** Tanpa login, tanpa biaya, tanpa batasan.
    
    ### ✨ Fitur Utama:
    - 🖊️ Generate dari text prompt
    - 🖼️ Transform gambar existing
    - 🎨 7 pilihan style unik (Anime, Pixel Art, Watercolor, Realistic, Fanart, Painting, Minecraft)
    - ⚡ Cepat dan gratis selamanya
    """)
    
    with gr.Tabs():
        
        # ========== TAB 1: TEXT TO IMAGE ==========
        with gr.TabItem("🖊️ Text ke Gambar", id="txt2img"):
            gr.Markdown("### Buat gambar dari deskripsi teks")
            
            with gr.Row():
                # Input column
                with gr.Column(scale=1, min_width=300):
                    gr.Markdown("#### ⚙️ Parameter Generate")
                    
                    prompt_txt = gr.Textbox(
                        label="📝 Prompt (Deskripsi Gambar)",
                        placeholder="Contoh: a cute cat with big eyes, sitting on a couch, sunlight from window",
                        lines=4,
                        info="Semakin detail, hasil semakin baik!"
                    )
                    
                    style_txt = gr.Dropdown(
                        choices=list(style_prompts.keys()),
                        value="Anime",
                        label="🎨 Pilih Style",
                        info="Pilih gaya visual untuk gambar Anda"
                    )
                    
                    with gr.Row():
                        num_images = gr.Slider(
                            minimum=1,
                            maximum=4,
                            value=1,
                            step=1,
                            label="📊 Jumlah Gambar",
                            info="1-4 gambar sekaligus"
                        )
                    
                    with gr.Row():
                        steps_txt = gr.Slider(
                            minimum=20,
                            maximum=50,
                            value=30,
                            step=5,
                            label="⚡ Steps (Quality)",
                            info="Lebih tinggi = lebih baik tapi lebih lambat"
                        )
                    
                    guidance_txt = gr.Slider(
                        minimum=1.0,
                        maximum=15.0,
                        value=7.5,
                        step=0.5,
                        label="🎯 Guidance Scale",
                        info="Seberapa sesuai dengan prompt (1-15)"
                    )
                    
                    btn_generate_txt = gr.Button(
                        "✨ Generate Gambar",
                        size="lg",
                        variant="primary",
                        scale=2
                    )
                    
                    message_txt = gr.Textbox(
                        label="📢 Status",
                        interactive=False,
                        value="🟢 Siap generate!"
                    )
                
                # Output column
                with gr.Column(scale=1, min_width=300):
                    gr.Markdown("#### 🖼️ Hasil Gambar")
                    output_txt = gr.Image(
                        label="Gambar yang Dihasilkan",
                        type="pil",
                        scale=2
                    )
            
            # Examples
            gr.Examples(
                examples=[
                    ["a serene landscape with mountains, lake, sunset, golden hour, oil painting", "Painting", 30, 7.5],
                    ["anime girl, long black hair, confident expression, school uniform", "Anime", 30, 7.5],
                    ["pixel art mushroom house, forest background, retro video game", "Pixel Art", 30, 7.5],
                    ["photorealistic cat face, detailed, 4k, professional photography", "Realistic", 30, 7.5],
                ],
                inputs=[prompt_txt, style_txt, steps_txt, guidance_txt],
                label="💡 Contoh Prompt"
            )
            
            btn_generate_txt.click(
                fn=text_to_image,
                inputs=[prompt_txt, style_txt, num_images, steps_txt, guidance_txt],
                outputs=[output_txt, message_txt],
                api_name="txt2img"
            )
        
        # ========== TAB 2: IMAGE TO IMAGE ==========
        with gr.TabItem("🖼️ Gambar ke Gambar", id="img2img"):
            gr.Markdown("### Transform gambar existing dengan AI")
            
            with gr.Row():
                # Input column
                with gr.Column(scale=1, min_width=300):
                    gr.Markdown("#### ⚙️ Parameter Generate")
                    
                    reference_image = gr.Image(
                        label="📸 Upload Gambar Referensi",
                        type="pil",
                        info="Max 10 gambar. Ukuran akan diresize otomatis ke 512x512"
                    )
                    
                    prompt_img = gr.Textbox(
                        label="📝 Prompt (Perubahan yang Diinginkan)",
                        placeholder="Contoh: ubah menjadi anime style dengan warna lebih cerah",
                        lines=4,
                        info="Jelaskan transformasi yang ingin dilakukan"
                    )
                    
                    style_img = gr.Dropdown(
                        choices=list(style_prompts.keys()),
                        value="Anime",
                        label="🎨 Pilih Style"
                    )
                    
                    strength = gr.Slider(
                        minimum=0.1,
                        maximum=1.0,
                        value=0.75,
                        step=0.05,
                        label="💪 Strength (Seberapa Banyak Perubahan)",
                        info="0.1 = sedikit berubah, 1.0 = sangat berubah"
                    )
                    
                    with gr.Row():
                        steps_img = gr.Slider(
                            minimum=20,
                            maximum=50,
                            value=30,
                            step=5,
                            label="⚡ Steps"
                        )
                        guidance_img = gr.Slider(
                            minimum=1.0,
                            maximum=15.0,
                            value=7.5,
                            step=0.5,
                            label="🎯 Guidance"
                        )
                    
                    btn_generate_img = gr.Button(
                        "✨ Generate Gambar",
                        size="lg",
                        variant="primary",
                        scale=2
                    )
                    
                    message_img = gr.Textbox(
                        label="📢 Status",
                        interactive=False,
                        value="🟢 Siap generate!"
                    )
                
                # Output column
                with gr.Column(scale=1, min_width=300):
                    gr.Markdown("#### 🖼️ Hasil Gambar")
                    output_img = gr.Image(
                        label="Gambar yang Dihasilkan",
                        type="pil",
                        scale=2
                    )
            
            btn_generate_img.click(
                fn=image_to_image,
                inputs=[prompt_img, reference_image, style_img, strength, steps_img, guidance_img],
                outputs=[output_img, message_img],
                api_name="img2img"
            )
    
    # Footer
    gr.Markdown("""
    ---
    
    ### 💡 Tips & Trik
    
    **Untuk hasil terbaik:**
    - 📝 **Prompt detail** → Hasil lebih sesuai harapan
    - 🎨 **Gunakan style tepat** → Sesuaikan dengan mood gambar
    - ⚡ **Adjust parameters** → Steps untuk quality, Guidance untuk accuracy
    - 🔄 **Image-to-Image** → Cocok untuk edit/transform gambar existing
    
    **Contoh Prompt Bagus:**
    ```
    "a serene landscape with mountains, lake reflection, sunset, golden hour lighting, oil painting style"
    "anime girl, long black hair, confident expression, school uniform, detailed, high quality"
    "pixel art mushroom house, forest background, retro video game style"
    ```
    
    ### 🔒 Privasi & Keamanan
    ✅ Tidak perlu login | ✅ Tidak ada data disimpan | ✅ Gratis selamanya | ✅ Open source
    
    ---
    
    **Made with ❤️ by ArzzTer** | [GitHub](https://github.com/ArzzTer/ai-image-generator-) | [Report Issue](https://github.com/ArzzTer/ai-image-generator-/issues)
    """)

# Launch application
if __name__ == "__main__":
    print("\n" + "="*60)
    print("🚀 Starting Gradio Interface...")
    print("="*60)
    print(f"\n🌐 Access the app at: http://localhost:7860")
    print("\n📝 Press Ctrl+C to stop the server\n")
    
    demo.launch(
        share=False,
        server_name="0.0.0.0",
        server_port=7860,
        show_error=True,
        show_api=True
    )