import sys,os,json,time,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/tmp/w');from h import key
items=json.load(open(sys.argv[1]));out=sys.argv[2];wd='/tmp/w/wav';os.makedirs(wd,exist_ok=True);os.makedirs(out,exist_ok=True)
todo=[(l,t,key(l,t)) for l,t in items if not os.path.exists(f'{out}/{key(l,t)}.ogg')]
print('todo',len(todo),'of',len(items),flush=True)
def norm(a):
    a=np.asarray(a,dtype=np.float32);p=float(np.max(np.abs(a))) if len(a) else 0
    return a*(0.89/p) if p>0 else a
zt=[x for x in todo if x[0]=='zh'];et=[x for x in todo if x[0]=='en']
bad=[]
if zt:
    import sherpa_onnx
    d='/tmp/tts/matcha-icefall-zh-baker/'
    cfg=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(matcha=sherpa_onnx.OfflineTtsMatchaModelConfig(acoustic_model=d+'model-steps-3.onnx',vocoder='/tmp/tts/vocos-22khz-univ.onnx',lexicon=d+'lexicon.txt',tokens=d+'tokens.txt',dict_dir=d+'dict'),num_threads=4),rule_fsts=d+'phone.fst,'+d+'date.fst,'+d+'number.fst',max_num_sentences=1)
    tts=sherpa_onnx.OfflineTts(cfg);t0=time.time()
    for i,(l,t,k) in enumerate(zt):
        n=sum(1 for c in t if '一'<=c<='鿿')
        a=tts.generate(t,sid=0,speed=0.8 if n<=2 else 0.95)
        if len(a.samples)<2000: bad.append(t)
        sf.write(f'{wd}/{k}.wav',norm(a.samples),a.sample_rate,subtype='PCM_16')
        if i%300==0: print('zh',i,round(time.time()-t0),flush=True)
if et:
    import wave
    from piper import PiperVoice
    v=PiperVoice.load('/tmp/tts/vits-piper-en_US-lessac-medium/en_US-lessac-medium.onnx');t0=time.time()
    for i,(l,t,k) in enumerate(et):
        ch=list(v.synthesize(t));a=np.concatenate([c.audio_float_array for c in ch]) if ch else np.zeros(0);sr=ch[0].sample_rate if ch else 22050
        if len(a)<2000: bad.append(t)
        sf.write(f'{wd}/{k}.wav',norm(a),sr,subtype='PCM_16')
        if i%300==0: print('en',i,round(time.time()-t0),flush=True)
lst='\n'.join(k for _,_,k in todo)
open('/tmp/w/enc.txt','w').write(lst)
subprocess.run(f"cat /tmp/w/enc.txt | xargs -P4 -I{{}} ffmpeg -nostdin -y -loglevel error -i {wd}/{{}}.wav -af adelay=100:all=1,apad=pad_dur=0.2 -ac 1 -c:a libopus -b:a 24k {out}/{{}}.ogg",shell=True,check=False)
print('bad',len(bad),bad[:20])
