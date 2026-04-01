# The Pitch Visualizer: From Words to Storyboard 🎬

URL : https://github.com/calmcreek/The-Pitch-Visualizer.git

## Project Description
**The Pitch Visualizer** is an AI-powered web application that transforms narrative text into a visual storyboard. By analyzing a paragraph of 3–5 sentences, the tool breaks the narrative into key scenes, enhances each segment into a visually descriptive prompt, and generates corresponding AI-created images. The result is a coherent multi-panel HTML storyboard that brings written stories to life — ideal for sales pitches, presentations, or creative storytelling.

This project automates the creative bottleneck of converting narratives into visuals, empowering users to produce personalized and engaging content instantly.

---

## Features
- **Text Input:** Accepts a block of narrative text as primary input.
- **Narrative Segmentation:** Breaks the input into logical scenes (sentence-based).
- **Intelligent Prompt Engineering:** Enhances each segment with descriptive, stylistic imagery cues.
- **Image Generation:** Uses Stable Diffusion (via Hugging Face) to generate unique images for each prompt.
- **Storyboard Presentation:** Renders images with captions in a clean HTML storyboard layout.
- **User-Selectable Styles:** Users can choose visual styles such as `photorealistic`, `cinematic`, or `fantasy realism`.

---

## Setup & Installation

Follow these steps to get the project running locally:

### 1. Clone the Repository
```bash
git clone https://github.com/calmcreek/The-Pitch-Visualizer.git
cd The-Pitch-Visualizer
````

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Your API Key (Optional)

If you have a Hugging Face account:

1. Create a `.env` file in the project root.
2. Add your API key:

```env
HF_API_KEY=your_huggingface_api_token
```

---

## Running the App

```bash
python app.py
```

Open your web browser and visit:

```
http://127.0.0.1:5000
```

Enter your narrative text (3–5 sentences), pick a style, and click **Generate Storyboard**.

---

## Design Choices & Prompt Engineering

### Narrative Segmentation

* Text is split into sentences using regex.
* A maximum of 5 scenes is used for clarity.
* Each segment is trimmed and cleaned to remove trailing punctuation.

### Prompt Engineering Methodology

Translating text into visually rich prompts is key. Steps include:

* Clean and trim the raw sentence.
* Enhance with descriptive attributes:

  * Cinematic lighting and atmosphere
  * Highly detailed scenes
  * Immersive environments
  * Consistent character appearance
  * Visual storytelling cues
  * User-selected style (photorealistic, cinematic, etc.)

**Example enhanced prompt:**

```
<scene text>, cinematic scene, highly detailed, realistic lighting, immersive environment, professional photography, consistent characters, storytelling focus, style: <user style>, ultra realistic, sharp focus, high quality
```

### Image Generation Settings

* Uses `StableDiffusionPipeline` from Hugging Face.
* `num_inference_steps` tuned for quality-performance balance.
* Negative prompts prevent unwanted styles (cartoon, sketch, low quality).
* Safety checker disabled to avoid black images.

---

## Storyboard Result

The generated storyboard is a simple HTML page that:

* Displays each image in sequence.
* Shows the original text segment as a caption.
* Includes a preview of the prompt that generated each image.

This layout makes it easy to visualize how AI interpreted each part of the narrative.

---

## Repository Contents

```text
The-Pitch-Visualizer/
├── app.py
├── requirements.txt
├── static/           # Generated images
├── .env              # API key file 
├── README.md
```

---

## Acknowledgements

This project leverages:

* Python
* Flask (Web Server)
* Hugging Face `diffusers` (Stable Diffusion)
* Torch (Model backend)
* python-dotenv (Environment configuration)

