"""Chatterbox Multilingual es-ES (MIT) en CPU. load() una vez; gen(texto) -> float32 a 24 kHz."""
import sys, os, time, logging, warnings
warnings.filterwarnings("ignore"); logging.disable(logging.WARNING)
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + "/demo/chatterbox/src")
import torch, numpy as np
from safetensors.torch import load_file
import chatterbox.tts as T
import chatterbox.models.t3.t3 as t3m; t3m.tqdm = lambda x, **k: x

BF16 = False  # medido el 28/12 en la máquina de la tarea: bf16 va más lento

def load(conds=None):
    torch.set_num_threads(os.cpu_count())
    ve = T.VoiceEncoder(); ve.load_state_dict(torch.load(D + "/m/ve.pt", weights_only=True)); ve.eval()
    c = T.T3ConfigMultilingual(); c.text_tokens_dict_size = T.T3_TEXT_VOCAB_SIZE
    t3 = T.T3(c); s = load_file(D + "/m/t3_es_es.safetensors"); t3.load_state_dict(s); del s; t3.eval()
    g = T.S3Gen(); s = load_file(D + "/m/s3gen_v3.safetensors"); g.load_state_dict(s, strict=False); del s; g.eval()
    tok = T.MTLTokenizer(D + "/m/" + T.TOKENIZER_FILENAME)
    f = t3.inference
    def inf(**k):  # bf16 solo en el modelo de lenguaje: el vocoder no lo admite
        with torch.autocast("cpu", dtype=torch.bfloat16, enabled=BF16):
            return f(**k)
    t3.inference = inf
    return T.ChatterboxTTS(t3, g, ve, tok, "cpu", conds=T.Conditionals.load(conds) if conds else None)
