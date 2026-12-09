import sys
from pocketsphinx import Decoder
d = Decoder(samprate=16000)
d.start_utt(); d.process_raw(open(sys.argv[1],'rb').read(), full_utt=True); d.end_utt()
print(' | '.join(f"{s.start_frame/100:.1f} {s.word}" for s in d.seg() if s.word not in ('<s>','</s>','<sil>','[NOISE]','(NULL)')))
