import torch
from kokoro import KModel, KPipeline
import numpy as np
import os

class KokoroEngine:
    def __init__(self, model_path="hexgrad/Kokoro-82M", device=None):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        print(f"Initializing KokoroEngine on {self.device}...")
        
        # Load the base model
        self.model = KModel().to(self.device).eval()
        # Initialize a dictionary to cache pipelines for different languages
        self.pipelines = {}
        
        # Available voices categorized
        self.voices = {
            "American English": ["af_heart", "af_bella", "af_nicole", "af_sarah", "af_sky", "am_adam", "am_michael", "am_fenrir", "am_puck"],
            "British English": ["bf_emma", "bf_isabella", "bm_george", "bm_lewis"],
            "Chinese (Mandarin)": ["zf_xiaobei", "zf_xiaoni", "zf_xiaoxiao", "zm_yunjian", "zm_yunxi", "zm_yunyang"],
            "Hindi": ["hf_alpha", "hf_beta", "hm_alpha", "hm_beta"],
            "Japanese": ["jf_alpha", "jf_gongitsune", "jf_nezumi", "jm_kumo"],
            "Spanish": ["ef_dora", "em_alex", "em_santa"],
            "French": ["ff_siwis"],
            "Italian": ["if_sara", "im_nicola"],
            "Portuguese": ["pf_dora", "pm_alex"]
        }
        
    def get_pipeline(self, lang_code):
        """Returns or creates a pipeline for the given language code."""
        if lang_code not in self.pipelines:
            print(f"Creating pipeline for language: {lang_code}")
            # We pass model=self.model to share the underlying weights
            self.pipelines[lang_code] = KPipeline(lang_code=lang_code, model=self.model, device=self.device)
        return self.pipelines[lang_code]

    def get_voice_list(self):
        all_voices = []
        for category in self.voices.values():
            all_voices.extend(category)
        return all_voices

    def generate(self, text, voice="af_heart", speed=1.0, lang='a'):
        """
        Generates audio from text using a specified voice.
        """
        pipeline = self.get_pipeline(lang)
        
        # Generator returns (gs, ps, audio)
        generator = pipeline(text, voice=voice, speed=speed)
        
        # Collect all audio segments
        all_audio = []
        for gs, ps, audio in generator:
            if audio is not None:
                all_audio.append(audio)
        
        if not all_audio:
            return None, 24000
            
        final_audio = np.concatenate(all_audio)
        return final_audio, 24000
