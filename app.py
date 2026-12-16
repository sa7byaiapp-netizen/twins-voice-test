import os
import json
import tempfile

# Import spaces before torch so ZeroGPU can configure CUDA correctly.
import spaces
import gradio as gr
import soundfile as sf
from huggingface_hub import snapshot_download
from voxcpm.core import VoxCPM
from voxcpm.model.voxcpm import LoRAConfig

HF_TOKEN = os.getenv("HF_TOKEN")

# Load both public model repositories once when the Space starts.
ADAPTER_DIR = snapshot_download("MLOpsMENA/Masry-Speech", token=HF_TOKEN or None)
BASE_DIR = snapshot_download("OpenBMB/VoxCPM2", token=HF_TOKEN or None)

with open(os.path.join(ADAPTER_DIR, "lora_config.json"), encoding="utf-8") as f:
    adapter_config = json.load(f)

lora_config = LoRAConfig(**adapter_config.get("lora_config", adapter_config))

model = VoxCPM.from_pretrained(
    hf_model_id=BASE_DIR,
    load_denoiser=False,
    optimize=False,
    lora_config=lora_config,
    lora_weights_path=ADAPTER_DIR,
)

@spaces.GPU(duration=60)
def generate_egyptian_voice(text):
    text = (text or "").strip()
    if not text:
        raise gr.Error("اكتب الجملة اللي عايز شاكر يقولها.")
    if len(text) > 400:
        raise gr.Error("خلّي النص 400 حرف أو أقل في النسخة التجريبية.")

    try:
        audio = model.generate(
            text="، " + text,
            reference_wav_path=None,
            cfg_value=1.5,
            normalize=False,
        )
        with tempfile.NamedTemporaryFile(prefix="shaker-", suffix=".wav", delete=False) as f:
            output_path = f.name
        sf.write(output_path, audio, model.tts_model.sample_rate)
        return output_path
    except gr.Error:
        raise
    except Exception as exc:
        raise gr.Error(f"حصل خطأ أثناء توليد الصوت: {type(exc).__name__}: {exc}") from exc

demo = gr.Interface(
    fn=generate_egyptian_voice,
    inputs=gr.Textbox(
        label="اكتب كلام شاكر",
        placeholder="بص يا صاحبي، عامل إيه النهارده؟",
        lines=3,
        max_lines=6,
    ),
    outputs=gr.Audio(label="صوت شاكر المصري", type="filepath"),
    title="شاكر — الصوت المصري",
    description="تجربة مستقلة لصوت مصري عامي باستخدام Masry-Speech وVoxCPM2. اكتب جملة قصيرة واضغط توليد الصوت.",
    examples=[
        ["بص يا صاحبي، عامل إيه النهارده؟"],
        ["ولا يهمك، أنا معاك ونحل الموضوع واحدة واحدة."],
    ],
    api_name="generate",
)

demo.queue(max_size=8, default_concurrency_limit=1).launch(
    server_name="0.0.0.0",
    server_port=7860,
)
