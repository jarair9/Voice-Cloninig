import gradio as gr
import os
import tempfile
from chatterbox_engine import ChatterboxEngine
from chatterbox_processor import ChatterboxScriptProcessor
import numpy as np

# Initialize components
engine = ChatterboxEngine()
processor = ChatterboxScriptProcessor(engine)

def tts_process(text, reference_audio, speed, exaggeration, cfg_weight, long_script_mode):
    try:
        if not text or text.strip() == "":
            return "Error: Please enter some text."
            
        # Process reference audio if provided
        custom_voice_path = None
        if reference_audio:
            custom_voice_path = processor.process_audio_upload(reference_audio)
            
        if long_script_mode:
            audio, sr = processor.process_long_script(
                text, 
                voice="default", 
                speed=speed, 
                custom_voice_path=custom_voice_path,
                exaggeration=exaggeration, 
                cfg_weight=cfg_weight
            )
        else:
            audio, sr = engine.generate(
                text, 
                voice="default", 
                speed=speed, 
                custom_voice_path=custom_voice_path,
                exaggeration=exaggeration, 
                cfg_weight=cfg_weight
            )
        
        if audio is None:
            return "Error: Failed to generate audio"
        
        # Save to temp file for playback
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            processor.save_audio(audio, sr, tmp.name)
            return tmp.name
    except Exception as e:
        return f"Error: {str(e)}"

# Premium Dark CSS
custom_css = """
.container { max-width: 800px !important; margin: auto !important; padding: 2rem !important; }
.header { text-align: center; margin-bottom: 2rem; }
.header h1 { 
    font-size: 2.5rem !important; 
    background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%); 
    -webkit-background-clip: text; 
    -webkit-text-fill-color: transparent; 
}
.generate-btn { 
    background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%) !important; 
    border: none !important; 
    color: white !important;
    font-weight: bold !important;
}
"""

with gr.Blocks(title="Chatterbox Simple", css=custom_css) as demo:
    with gr.Column(elem_classes="container"):
        with gr.Column(elem_classes="header"):
            gr.Markdown("# 🎭 Chatterbox Voice Clone")
            gr.Markdown("Drop a voice sample and some text to begin.")

        with gr.Group():
            ref_audio = gr.Audio(
                label="Step 1: Reference Voice (Optional)", 
                type="filepath",
                sources=["upload", "microphone"]
            )
            
            text_input = gr.Textbox(
                label="Step 2: Text to Speak", 
                placeholder="Enter text here...", 
                lines=5
            )

        with gr.Accordion("⚙️ Options", open=False):
            with gr.Row():
                speed = gr.Slider(0.5, 2.0, value=1.0, label="Speed")
                exaggeration = gr.Slider(0.0, 1.0, value=0.5, label="Exaggeration (Emotion)")
            with gr.Row():
                cfg_weight = gr.Slider(0.0, 1.0, value=0.5, label="CFG Weight")
                long_script = gr.Checkbox(label="Long Script Mode", value=False)

        generate_btn = gr.Button("⚡ Generate Speech", variant="primary", elem_classes="generate-btn")
        
        audio_output = gr.Audio(label="Result", type="filepath")

    generate_btn.click(
        tts_process,
        inputs=[text_input, ref_audio, speed, exaggeration, cfg_weight, long_script],
        outputs=audio_output
    )

if __name__ == "__main__":
    demo.launch(share=True)
