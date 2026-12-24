import sys;sys.path.insert(0,"/home/claude/tts2")
import check_voice as c,sherpa_onnx as so,subprocess,numpy as np
r=so.OfflineRecognizer.from_whisper(encoder=c.BASE+"encoder.int8.onnx",decoder=c.BASE+"decoder.int8.onnx",tokens=c.BASE+"tokens.txt",language="es",task="transcribe",num_threads=2)
a=np.frombuffer(subprocess.run("ffmpeg -v error -i capitulo-1-paco-y-el-autobus.mp4 -ac 1 -ar 16000 -f f32le -".split(),capture_output=True).stdout,"float32")
s=r.create_stream();s.accept_waveform(16000,a);r.decode_stream(s);print("OIDO:",s.result.text)
