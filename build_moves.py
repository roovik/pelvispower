# Permanent move pages. exec'd from build_site.py (shares page, E, P, PAGES, DAYS, MDAYS, DOZEN, MDOZ, icon).
# URL contract (printed in QR codes, never change): /women/moves/<slug>/ and /men/moves/<slug>/
WS=['the-soft-drop','the-slow-squeeze','the-full-lift','quick-flicks','long-holds','the-elevator','the-rock','the-bridge','the-rosebud-wink','the-squat-squeeze','the-pulse','the-edge']
MS=['the-soft-drop','the-root-squeeze','the-full-lift','the-salute','the-pillar','the-elevator','the-rock','the-bridge','the-back-door-wink','the-squat-squeeze','the-pulse','the-edge']
WN=[n for n,_,_ in DOZEN]; WD=[d for _,d,_ in DOZEN]
MN=[n for n,_ in MDOZ]; MD=[d for _,d in MDOZ]
WALIAS=['Soft Drop','Slow Squeeze','Full Lift','Quick Flicks','Long Holds','Elevator','Rock','Bridge','Rosebud Wink','Squat Squeeze','Pulse','Edge']
MALIAS=['Soft Drop','Root Squeeze','Full Lift','Salute','Pillar','Elevator','Rock','Bridge','Back Door Wink','Squat Squeeze','Pulse','Edge']
# cues: (set up, do it, feel it, common slip, easier, harder)
SHARED={
0:("Lie on your back, knees bent, or sit comfortably. Let your jaw and shoulders soften.","Breathe in low and slow. As you breathe out, let the whole pelvic floor drop and spread, as if it were melting into the mat.","A heavy, warm, open feeling, and a belly that stays soft.","Pushing or bearing down. A Soft Drop is a release, never a push.","Do it lying down with a hand on your belly to feel the breath.","Hold the release through three full breaths while staying completely relaxed."),
2:("Sit tall or lie down with knees bent. Start from a full Soft Drop.","Breathe out and draw everything up and in, front and back together, as if lifting a marble with your pelvis. Breathe in and let go all the way.","A smooth lift inside, with the buttocks, thighs and belly staying quiet.","Holding your breath, or clenching the buttocks and thighs to help.","Lift at half strength and release slowly.","Lift while standing, or add a slow count of five at the top."),
5:("Sit or lie down. Imagine a small elevator inside your pelvis with ten floors.","Lift one floor, pause, lift another. Climb as high as stays comfortable, then come down one floor at a time, finishing with a full Soft Drop.","Distinct steps, each a little higher and each fully controlled.","Racing up and dropping straight down. The slow descent is the real work.","Use only three floors and move slowly.","Add floors, or pause two breaths on each one."),
6:("Lie on your back with knees bent and feet flat, or kneel on all fours.","Tilt your pelvis so your lower back presses into the mat, then tilt it the other way. Then make slow hip circles, a few each direction.","A loose, easy motion low in the back and around the hips.","Moving from the knees and ribs. The movement belongs to the pelvis.","Make the tilts small and slow.","Add a gentle lift of the pelvic floor on every tilt."),
7:("Lie on your back with knees bent, feet flat and hip-width apart, arms by your sides.","Breathe out and lift your hips until shoulders, hips and knees make one line. Lift the pelvic floor at the top, then release it and lower slowly, one vertebra at a time.","The back of your thighs and buttocks working, with the pelvic floor joining in at the top.","Arching the lower back or letting the knees fall apart.","Lift only a few inches and skip the hold.","Hold the lift at the top for five breaths, or try one leg at a time."),
9:("Stand with feet hip-width apart, or stand with a chair for balance.","Sit back and down into a squat. As you rise, breathe out and lift the pelvic floor. Breathe in and release at the bottom.","Strong legs and a lift that rides up with you.","Dropping the knees inward or rounding the back.","Do a half squat, or lift from a chair.","Add a slow count of four on the way up."),
10:("Lie back comfortably with knees bent, or sit tall. Warm up with one Soft Drop.","Squeeze and release in a steady rhythm, like a heartbeat or a gentle drum, about one beat per second. Keep the beat even and the breathing easy.","A rolling, steady wave that grows more even with practice.","Rushing the beat, or tightening the belly and buttocks to keep time.","Start with ten slow beats and rest.","Stay in the rhythm for a full minute, then slow it down gradually."),
11:("Lie back on a mat with knees bent, or sit on a firm cushion. Wear something thin and comfortable. Warm up with a Soft Drop.","Add light, steady pressure through your clothes while your attention builds. Let your arousal rise, hold at the top, and then release it fully with a Soft Drop.","A rising wave, a pause at the top, and a long soft release.","Rushing to the finish. The Edge is a slow climb and a deliberate pause.","Keep the pressure very light and stay shorter than you think you need.","Lengthen the climb with slower breaths and a longer pause at the top."),
}
WOMEN={
1:("Sit or lie with knees bent. Start from a full Soft Drop.","Breathe out and gently squeeze at the front, as if stopping the flow of pee, then breathe in and release completely.","A small, precise squeeze at the front that fades to nothing on the release.","Squeezing the buttocks or holding the breath.","Squeeze at one third strength and release slowly.","Squeeze to two thirds and hold for two seconds."),
3:("Lie on your back with knees bent, or sit tall. Start relaxed.","Squeeze fast and let go fast, over and over, like a flickering light. Stay light and quick, and let the release be complete each time.","A quick flutter that is easy to repeat.","Letting the release get lazy so the muscle never fully lets go.","Do five flicks at a relaxed pace.","Count your flicks in 30 seconds and try to beat the number."),
4:("Lie down or sit tall. Do one Soft Drop first.","Lift, hold the lift and keep breathing normally, then release fully. Build the hold second by second across the month.","A steady, quiet effort that you can keep going while talking.","Holding your breath, or letting the lift fade as the count rises.","Hold for three seconds and rest for six.","Hold for ten seconds, or add a second lift on top."),
8:("Lie on your back with knees bent. Warm up with a Soft Drop.","Make a small, quick squeeze and release of the back door, the muscle ring around the rosebud, as if stopping gas. Keep the front quiet.","A tiny, precise movement behind, with the front staying still.","Squeezing the buttocks, or pulling the whole floor up.","Do a single slow wink and rest.","Do five quick winks in a row."),
}
MEN={
1:("Sit or lie with knees bent. Start from a full Soft Drop.","Breathe out and gently squeeze at the base, as if holding back a stream of pee, then breathe in and let go completely.","A small, precise squeeze at the base that fades to nothing on the release.","Squeezing the buttocks, tightening the belly or holding the breath.","Squeeze at one third strength and release slowly.","Squeeze to two thirds and hold for two seconds."),
3:("Lie on your back with knees bent. Wear thin, light clothing so you can see what is happening.","Squeeze and release quickly, and let the trunk bob up and down as the muscles work. Stay light and quick, and let the release be complete each time.","A quick flutter, and a trunk that bobs each time you squeeze.","Letting the release get lazy so the muscle never fully lets go.","Do five salutes at a relaxed pace.","Count your salutes in 30 seconds and try to beat the number."),
4:("Lie down or sit tall. Do one Soft Drop first.","Lift, hold the lift and keep breathing normally, then release fully. Build the hold second by second across the month.","A steady, quiet effort that you can keep going while talking.","Holding your breath, or letting the lift fade as the count rises.","Hold for three seconds and rest for six.","Hold for ten seconds, or add a second lift on top."),
8:("Lie on your back with knees bent. Warm up with a Soft Drop.","Make a small, quick squeeze and release of the back door, the muscle ring around the rosebud, as if stopping gas. Keep the front quiet.","A tiny, precise movement behind, with the front staying still.","Squeezing the buttocks, or pulling the whole floor up.","Do a single slow wink and rest.","Do five quick winks in a row."),
}
def cues(i,men):
    d=dict(SHARED); d.update(MEN if men else WOMEN); c=d[i]
    return c
LABELS=['Set up','Do it','What you should feel','Common slip','Easier version','Harder version']
def days_using(DD,alias):
    out=[]
    for n,d in DD.items():
        txt=' '.join(d['set'])
        if re.search(r'\b'+re.escape(alias)+r'\b',txt,re.I): out.append(n)
    return out
def build_moves(men):
    base='/men' if men else '/women'
    S=MS if men else WS; N=MN if men else WN; D=MD if men else WD; A=MALIAS if men else WALIAS; DD=MDAYS if men else DAYS
    # move index
    cards=''
    for i,s in enumerate(S):
        img=f'/assets/pics/men/{s}.png' if men else f'/assets/pics/{s}.svg'
        cards+=f'<a class="dz mv" href="{base}/moves/{s}/"><img class="ic big" src="{img}" alt="" loading="lazy"><h3>{i+1}. {E(N[i])}</h3><p>{E(D[i])}</p></a>'
    page(f'{base}/moves/',f'The Twelve Moves | PelvisPower for {"Men" if men else "Women"}','All twelve moves of the Daily Dozen, each with its own page.',
         f'<p class="kick">The Move Library</p><h1>The Twelve Moves</h1><p class="sub">Tap a move to see how it is done</p><div class="dozen">{cards}</div><p class="c"><a class="btn alt" href="{base}/">All 30 Days</a></p>',active=base+'/',main_class='wide')
    for i,s in enumerate(S):
        su,do,fe,sl,ea,ha=cues(i,men)
        img=f'/assets/pics/men/{s}.png' if men else f'/assets/pics/{s}.svg'
        photo='' if men else f'<img class="mvphoto" src="/assets/moves/{s}.jpg" width="800" height="1200" alt="{E(N[i])} demonstrated on a mat" loading="lazy">'
        used=days_using(DD,A[i])
        b=f'<p class="kick">Move {i+1} of 12</p><h1>{E(N[i])}</h1><p class="sub">{E(D[i])}</p><div class="mvtop">{photo}<div><img class="ic big" src="{img}" alt="">'
        b+='<dl class="mvsteps">'+''.join(f'<dt>{l}</dt><dd>{E(t)}</dd>' for l,t in zip(LABELS,[su,do,fe,sl,ea,ha]))+'</dl></div></div>'
        b+='<div class="set vid"><h2>Video</h2><p>A short video of this move is on the way. This page address stays the same, so the video will appear here.</p></div>'
        if used: b+=f'<p class="used">Featured on {", ".join(f"<a href={base}/day-{d:02d}/>Day {d}</a>" for d in used)}</p>'
        b+=f'<p class="period">Pain, pressure or anything that feels wrong is a signal to stop and soften. A pelvic floor physical therapist can help with form.</p>'
        pv=f'<a href="{base}/moves/{S[i-1]}/">← {E(N[i-1])}</a>' if i>0 else f'<a href="{base}/moves/">← All moves</a>'
        nx=f'<a href="{base}/moves/{S[i+1]}/">{E(N[i+1])} →</a>' if i<11 else f'<a href="{base}/moves/">All moves →</a>'
        b+=f'<div class="pn">{pv}<a href="{base}/moves/">All moves</a>{nx}</div>'
        page(f'{base}/moves/{s}/',f'{N[i]} | PelvisPower for {"Men" if men else "Women"}',D[i],b,active=base+'/',main_class='wide')
    # tell dozen page about move pages
    return S,N,A,DD
MOVEMAP={}
for _men in (False,True):
    _S,_N,_A,_DD=build_moves(_men)
    MOVEMAP['men' if _men else 'women']=(_S,_N,_A)

# ---- post-process: link day pages and dozen pages to the move pages
def _rw(path,fn):
    f=os.path.join(OUT,path.strip('/'),'index.html'); t=open(f).read(); n=fn(t)
    if n!=t: open(f,'w').write(n)
for _men in (False,True):
    base='/men' if _men else '/women'; S,N,A=MOVEMAP['men' if _men else 'women']; DD=MDAYS if _men else DAYS
    for n,d in DD.items():
        txt=' '.join(d['set']); ms=[i for i,a in enumerate(A) if re.search(r'\b'+re.escape(a)+r'\b',txt,re.I)]
        if not ms: continue
        img=lambda s:(f'/assets/pics/men/{s}.png' if _men else f'/assets/pics/{s}.svg')
        blk='<div class="daymoves"><h2>Moves in Today\'s Set</h2><div class="dozen mini">'+''.join(f'<a href="{base}/moves/{S[i]}/"><img class="ic" src="{img(S[i])}" alt="" loading="lazy"><span>{E(N[i])}</span></a>' for i in ms)+'</div></div>'
        _rw(f'{base}/day-{n:02d}/',lambda t:t.replace('<p class="c noprint">',blk+'<p class="c noprint">',1) if 'daymoves' not in t else t)
    _rw(f'{base}/dozen/',lambda t:__import__('re').sub(r'(<div class="dz" id="[^"]+">.*?<h3>)(\d+)\. ([^<]+)(</h3>)',lambda m:f'{m.group(1)}<a href="{base}/moves/{S[int(m.group(2))-1]}/">{m.group(2)}. {m.group(3)}</a>{m.group(4)}',t,flags=__import__('re').S))
