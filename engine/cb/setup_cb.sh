#!/usr/bin/env bash
# Chatterbox Multilingual es-ES (MIT) para CPU, en /home/claude/cb. ~3,2 GB de modelo + PyTorch. Si algo falla, voz.py usa Supertonic.
set -e
R=$(cd "$(dirname "$0")" && pwd); D=/home/claude/cb; mkdir -p $D/m; cp "$R"/*.py "$R"/*.pt $D/; cd $D
ES=https://huggingface.co/ResembleAI/Chatterbox-Multilingual-es-es/resolve/7262b364e3222ba9446c9289e7485eadc47ed902
BA=https://huggingface.co/ResembleAI/chatterbox/resolve/5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18
SP=https://huggingface.co/spaces/ResembleAI/Chatterbox-Multilingual-TTS-es-es/resolve/f7991c03de6130583b1f103477d139de96329994
get(){ [ -s "$2" ] || { mkdir -p "$(dirname "$2")"; curl -sfL --retry 4 --retry-delay 5 -o "$2.part" "$1" && mv "$2.part" "$2"; }; }
get $ES/t3_es_es.safetensors m/t3_es_es.safetensors; get $ES/s3gen_v3.safetensors m/s3gen_v3.safetensors
get $ES/grapheme_mtl_merged_expanded_v1.json m/grapheme_mtl_merged_expanded_v1.json
get $BA/ve.pt m/ve.pt; get $BA/Cangjie5_TC.json m/Cangjie5_TC.json
echo "d85844b13ea8cb45e95b8d84a55bcfeccb2d743035cf304ee3d778fc6be39546  m/t3_es_es.safetensors" | sha256sum -c --quiet
while read -r f; do get $SP/$f demo/$f; done < "$R/codigo.txt"
[ -x venv/bin/python ] || python3 -m venv --system-site-packages venv
./venv/bin/pip install -q torch==2.16.0 torchaudio==2.11.1 transformers==4.46.3 diffusers==0.29.0 omegaconf==2.4.0 conformer==0.3.2 safetensors==0.8.0 librosa==1.1.0 resampy==0.4.3 s3tokenizer==0.3.0 resemble-perth==1.0.1 "setuptools<81" sherpa-onnx num2words
./venv/bin/python -c "import cbx" && touch ok && echo "Chatterbox listo"
