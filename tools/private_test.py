"""Never publishes: makes Instagram containers from privately uploaded pictures and stops."""
import glob, sys
from pathlib import Path
from bot.common import ROOT
from bot.platforms.meta import Meta
pics=[Path(p) for p in sorted(glob.glob(str(ROOT/"queue/2026-12-2*/media/**/*.jpg"),recursive=True))]
feed=[p for p in pics if "c" == p.name[0]][:2] or pics[:2]
story=[p for p in pics if p.name[0]=="s"][:1] or pics[-1:]
bad=0
for pre in ("META","META_PRESTIGE"):
    m=Meta(pre).find_ids(); hosted=[]
    print(pre,"fb",m.ready_fb(),"ig",m.ready_ig())
    try:
        for p,d in [(feed[0],{"caption":"test"}),*[(p,{"is_carousel_item":"true"}) for p in feed],(story[0],{"media_type":"STORIES"})]:
            c=m._ig_container(p,lambda u:m.post(f"{m.ig_id}/media",data={"image_url":u,**d}),None,hosted)
            print("  OK accepted, not published:",p.name,list(d))
    except Exception as e:
        bad=1; print("  FAILED",type(e).__name__,str(e).replace(m.token or "~","***")[:300])
    for h in hosted: m.unhost(h)
    print("  cleaned up",len(hosted))
sys.exit(bad)
