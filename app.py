from flask import Flask, request
import re
import os
from dotenv import load_dotenv
from diffusers import StableDiffusionPipeline
import torch

# -------------------------------
# Load environment variables
# -------------------------------
load_dotenv()
app = Flask(__name__)

# -------------------------------
# HF API Key (optional)
# -------------------------------
hf_api_key = os.getenv("HF_API_KEY")
if hf_api_key:
    print("✅ HF_API_KEY loaded")
else:
    print("⚠️ HF_API_KEY not found (optional)")

# -------------------------------
# Load Stable Diffusion pipeline (CPU)
# -------------------------------
print("🚀 Loading Stable Diffusion pipeline...")
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float32
)
pipe = pipe.to("cpu")

# Disable safety checker to avoid black images
pipe.safety_checker = lambda images, clip_input: (images, [False] * len(images))
print("✅ Pipeline ready (CPU mode, safety disabled)")

# -------------------------------
# 1. Narrative Segmentation
# -------------------------------
def segment_text(text):
    sentences = re.split(r'(?<=[.!?]) +', text)
    print(f"DEBUG: Segmented text into {len(sentences)} sentences")
    return [s.strip() for s in sentences if s.strip()]

# -------------------------------
# 2. Intelligent Prompt Engineering
# -------------------------------
def enhance_prompt(sentence, style):
    # Clean sentence: remove trailing commas or extra whitespace
    sentence = sentence.strip().rstrip(",.;")
    
    # Limit prompt length (optional safety)
    max_words = 80
    words = sentence.split()
    if len(words) > max_words:
        sentence = " ".join(words[:max_words])
    
    prompt = f"{sentence}, cinematic scene, highly detailed, realistic lighting, immersive environment, professional photography, consistent characters, storytelling focus, style: {style}, ultra realistic, sharp focus, high quality"
    print(f"DEBUG: Enhanced prompt: {prompt[:120]}...")
    return prompt

# -------------------------------
# 3. Image Generation
# -------------------------------
def generate_image(prompt, scene_index):
    try:
        print("DEBUG: Generating image...")
        with torch.no_grad():
            image = pipe(
                prompt,
                guidance_scale=8.5,
                num_inference_steps=25,
                height=512,
                width=512,
                negative_prompt="cartoon, drawing, sketch, crayon, low quality, blurry, distorted"
            ).images[0]

        filename = f"static/scene_{scene_index}.png"
        os.makedirs("static", exist_ok=True)
        image.save(filename)
        print(f"DEBUG: Saved image: {filename}")
        return filename

    except Exception as e:
        print("❌ Image generation error:", e)
        return "https://via.placeholder.com/512?text=Image+Error"

# -------------------------------
# 4. Home Page
# -------------------------------
@app.route("/")
def home():
    return """
    <html>
    <head><title>Storyboard Generator</title></head>
    <body style="font-family: Arial; text-align:center; padding:40px;">
        <h1>🎬 Storyboard Generator</h1>
        <form action="/generate" method="post">
            <textarea name="text" rows="6" cols="60" placeholder="Paste your story here..."></textarea><br><br>
            <label>Choose Style:</label>
            <select name="style">
                <option>photorealistic</option>
                <option>cinematic</option>
                <option>digital art</option>
                <option>fantasy realism</option>
            </select><br><br>
            <button type="submit">Generate Storyboard</button>
        </form>
    </body>
    </html>
    """

# -------------------------------
# 5. Generate Storyboard
# -------------------------------
@app.route("/generate", methods=["POST"])
def generate():
    text = request.form.get("text")
    style = request.form.get("style", "photorealistic")

    if not text:
        return "<p style='color:red'>⚠️ No text provided!</p>"

    segments = segment_text(text)[:5]  # limit to 5 scenes
    print(f"DEBUG: Generating storyboard for {len(segments)} segments")

    html = """
    <html>
    <head><title>Storyboard</title></head>
    <body style="font-family: Arial; text-align:center;">
        <h1>🎥 Your Storyboard</h1>
    """

    for i, seg in enumerate(segments, start=1):
        prompt = enhance_prompt(seg, style)
        image_url = generate_image(prompt, i)

        html += f"""
        <div style="margin:30px;">
            <h3>Scene {i}</h3>
            <img src="{image_url}" width="512"><br>
            <p><b>{seg}</b></p>
            <p style="font-size:12px;color:gray;">
                Prompt preview: {prompt[:120]}...
            </p>
        </div>
        """

    html += "</body></html>"
    print("DEBUG: Storyboard generation complete")
    return html

# -------------------------------
# Run App
# -------------------------------
if __name__ == "__main__":
    print("🚀 Starting Flask app on http://127.0.0.1:5000")
    app.run(debug=True)