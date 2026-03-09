# Chatterbox TTS Voice Cloning App

A Gradio-based voice cloning application using the Chatterbox TTS model with support for long scripts and multilingual text-to-speech.

## Features

- 🎭 **Voice Cloning**: Upload audio samples to create custom voices
- 🌍 **Multilingual Support**: 23 languages supported including English, Spanish, French, Chinese, and more
- 📝 **Long Script Handling**: Automatic chunking for long texts
- 🎯 **Paralinguistic Tags**: Support for expressive speech with tags like [chuckle], [gasp], [sigh]
- ⚡ **High-Quality Audio**: State-of-the-art TTS with natural voice synthesis

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python chatterbox_app.py
```

## Usage

### Voice Cloning
1. Upload a 5-30 second audio sample of the voice you want to clone
2. Give your custom voice a name
3. Click "Clone Voice"
4. The voice will appear in the voice selection dropdown

### Text-to-Speech
1. Enter your text in the script content area
2. Select a voice (including your custom cloned voices)
3. Choose the language
4. Adjust speed if needed
5. Enable "Optimize for Long Scripts" for texts over 500 characters
6. Click "Generate Audio"

### Paralinguistic Tags
Add these tags to your text for more expressive speech:
- `[chuckle]` - Light laugh
- `[laugh]` - Full laugh
- `[gasp]` - Sharp intake of breath
- `[sigh]` - Expressive sigh
- `[cough]` - Cough sound
- `[clears_throat]` - Throat clearing

Example:
```
Hi there, Sarah here from MochaFone [chuckle], have you got one minute to chat about the billing issue?
```

## Supported Languages

- Arabic (ar), Danish (da), German (de), Greek (el)
- English (en), Spanish (es), Finnish (fi), French (fr)
- Hebrew (he), Hindi (hi), Italian (it), Japanese (ja)
- Korean (ko), Malay (ms), Dutch (nl), Norwegian (no)
- Polish (pl), Portuguese (pt), Russian (ru), Swedish (sv)
- Swahili (sw), Turkish (tr), Chinese (zh)

## Model Types

The app supports three Chatterbox model variants:

1. **Multilingual** (default): Supports 23 languages
2. **Turbo**: Faster generation, requires audio reference
3. **Standard**: English-only, basic model

To change the model type, modify the initialization in `chatterbox_app.py`:
```python
engine = ChatterboxEngine(model_type="turbo")  # or "standard"
```

## File Structure

```
├── chatterbox_app.py      # Main Gradio application
├── chatterbox_engine.py   # Chatterbox TTS engine wrapper
├── chatterbox_processor.py # Script processing and audio handling
├── requirements.txt       # Python dependencies
└── README_chatterbox.md   # This file
```

## Deployment on Hugging Face Spaces

This app is designed to work on Hugging Face Spaces. When deploying:

1. Create a new Space with Python SDK
2. Upload all files to the Space
3. The app will automatically install dependencies and launch

## Notes

- For best voice cloning results, use clean, clear audio samples
- Custom voices are stored in memory during the session
- Long scripts are automatically chunked to handle memory constraints
- The app supports various audio formats for voice cloning uploads

## Troubleshooting

**Numpy Issues**: If you encounter numpy compatibility issues, try:
```bash
pip install numpy==1.24.3
```

**Memory Issues**: For very long scripts, enable the "Optimize for Long Scripts" option.

**Audio Quality**: Ensure your reference audio is at least 16kHz sample rate for best cloning results.
