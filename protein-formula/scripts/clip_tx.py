import sys, soundfile as sf
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8")
a,sr=sf.read(sys.argv[1], dtype="float32")
for rng in sys.argv[2:]:
    s,e=map(float,rng.split(':'))
    segs,_=m.transcribe(a[int(s*sr):int(e*sr)], language="ms", word_timestamps=True)
    print(rng, ' '.join(f"{w.word.strip()}@{w.start+s:.2f}" for sg in segs for w in sg.words), flush=True)
