# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Holographic creation engine v2 (classical toy, offline).

Historical and optical study of flags across New Brunswick, Acadia, and
the wider world - built for offline inspection and spatial/holographic
presentation.
Status tags: REPORTED (archival dates/blazons) - TARGET (holographic
staging) - SYNTHETIC (cloth/parallax shaders).
Maintainer: Jean-Francois Brisson (Fredericton, NB) - sparkainlpx.xyz

Identity AND consent: community stories closed by default; only public,
sourced REPORTED layers open without cultural-authority consent.
TARGET/SYNTHETIC elements are staging/shaders, never presented as history.
"""
import json, os

STATUS_TAGS = ("REPORTED", "TARGET", "SYNTHETIC")

# Every fact carries a status tag. REPORTED needs a source; TARGET and
# SYNTHETIC are staging/shader elements and must never read as history.
FACTS = [
    {"id": "nb-name", "flag": "new-brunswick", "status": "REPORTED",
     "en": "Brunswick = Braunschweig; named 1784 honouring George III, Duke/Elector of Brunswick-Luneburg",
     "fr": "Brunswick = Braunschweig; nomme en 1784 en l'honneur de George III, duc/electeur de Brunswick-Lunebourg",
     "source": "SOURCES.md (Gov. of Canada; Goethe-Institut Canada)"},
    {"id": "nb-lion", "flag": "new-brunswick", "status": "REPORTED",
     "en": "Gold lion on red reflects BOTH England AND the Duchy of Brunswick - not German-only",
     "fr": "Le lion d'or sur rouge reflete l'Angleterre ET le duche de Brunswick - pas seulement l'Allemagne",
     "source": "SOURCES.md (Government of New Brunswick)"},
    {"id": "nb-ship", "flag": "new-brunswick", "status": "REPORTED",
     "en": "Ancient galley (lymphad): shipping + shipbuilding; Loyalist arrival is a secondary reading",
     "fr": "Galere ancienne (lymphad) : navigation + construction navale; l'arrivee loyaliste est une lecture secondaire",
     "source": "SOURCES.md (Government of New Brunswick)"},
    {"id": "nb-dates", "flag": "new-brunswick", "status": "REPORTED",
     "en": "Arms 26 May 1868 (Queen Victoria); flag proclaimed 24 Feb 1965",
     "fr": "Armes le 26 mai 1868 (reine Victoria); drapeau proclame le 24 fevrier 1965",
     "source": "SOURCES.md (Government of New Brunswick)"},
    {"id": "nb-peoples", "flag": "new-brunswick", "status": "REPORTED",
     "en": "Mi'kmaq, Wolastoqiyik, Passamaquoddy, Acadian, British/Loyalist, Scottish, Irish, German",
     "fr": "Mi'kmaq, Wolastoqiyik, Passamaquoddy, Acadiens, Britanniques/Loyalistes, Ecossais, Irlandais, Allemands",
     "source": "public names only; community stories closed until consent"},
    {"id": "acadia-flag", "flag": "acadia", "status": "REPORTED",
     "en": "Acadian flag adopted 1884 at Miscouche: blue white red, gold star",
     "fr": "Drapeau acadien adopte en 1884 a Miscouche : bleu blanc rouge, etoile d'or",
     "source": "starter set; verify primary source before public exhibit"},
    {"id": "stage-layers", "flag": "new-brunswick", "status": "TARGET",
     "en": "Five layers peel open: SEE, SYMBOLS, ORIGIN JOURNEY, PEOPLES, TODAY (staging target)",
     "fr": "Cinq couches s'ouvrent : VOIR, SYMBOLES, VOYAGE D'ORIGINE, PEUPLES, AUJOURD'HUI (cible de mise en scene)",
     "source": "design target, not history"},
    {"id": "stage-guide", "flag": "new-brunswick", "status": "TARGET",
     "en": "Guide + layers on cheap light first; volumetric last (staging target)",
     "fr": "Guide + couches sur lumiere peu chere d'abord; volumetrique en dernier (cible)",
     "source": "design target, not history"},
    {"id": "shader-cloth", "flag": "new-brunswick", "status": "SYNTHETIC",
     "en": "Cloth wave is a synthetic shader; amplitude has an interior optimum in the toy",
     "fr": "L'onde du tissu est un shader synthetique; amplitude optimale interieure dans le toy",
     "source": "synthetic shader, not cloth physics of a real flag"},
    {"id": "shader-parallax", "flag": "new-brunswick", "status": "SYNTHETIC",
     "en": "Parallax depth is synthetic; excessive depth hurts symbol reading in the toy",
     "fr": "La profondeur parallaxe est synthetique; trop de profondeur nuit a la lecture dans le toy",
     "source": "synthetic shader, not optics of a real hologram"},
]

def validate_facts(facts=FACTS):
    errors = []
    for f in facts:
        if f.get("status") not in STATUS_TAGS:
            errors.append(f"{f.get('id')}: bad status")
        if f.get("status") == "REPORTED" and not f.get("source"):
            errors.append(f"{f.get('id')}: REPORTED without source")
        if not f.get("en") or not f.get("fr"):
            errors.append(f"{f.get('id')}: missing EN/FR")
    return errors

def open_facts(consent=False):
    """Public facts open; community stories are not in FACTS at all -
    they stay closed until cultural-authority consent adds them."""
    return list(FACTS)

def build_html():
    facts_json = json.dumps(FACTS, ensure_ascii=False)
    return """<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Holographic Flag History - NB / Acadia / World</title>
<style>
body{background:#04101e;color:#fff;font-family:system-ui,sans-serif;text-align:center;margin:0;padding:16px}
body.hc{background:#000;color:#ffff00}
h1{font-size:clamp(22px,4vw,40px)} button{font-size:17px;margin:5px;padding:10px 16px;border-radius:12px;cursor:pointer}
.chip{display:inline-block;padding:3px 10px;border-radius:999px;font-weight:700;font-size:13px}
.REPORTED{background:#14532d;color:#bbf7d0}.TARGET{background:#713f12;color:#fde68a}.SYNTHETIC{background:#312e81;color:#c7d2fe}
#out{max-width:780px;margin:14px auto;font-size:20px;line-height:1.45}
canvas{max-width:min(92vw,820px);width:100%;border-radius:14px;box-shadow:0 0 70px #29b6f6}
label{margin:0 8px}
</style></head><body>
<h1>💙 Touch the lion. Touch the ship. / Touche le lion, touche le bateau.</h1>
<p>For a 5-year-old: a flag is a picture that tells a story. /
Pour un enfant de 5 ans : un drapeau est une image qui raconte une histoire.</p>
<p><span class="chip REPORTED">REPORTED archival</span>
<span class="chip TARGET">TARGET staging</span>
<span class="chip SYNTHETIC">SYNTHETIC shader</span></p>
<canvas id="cv" width="820" height="460" aria-label="Synthetic cloth and parallax flag"></canvas>
<div>
<button onclick="setLang('en')">EN</button><button onclick="setLang('fr')">FR</button>
<label><input type="checkbox" id="rm"> Reduced motion / Mouvement reduit</label>
<label><input type="checkbox" id="hc" onchange="document.body.classList.toggle('hc',this.checked)"> High contrast</label>
</div>
<div id="btns"></div>
<p id="out" role="status"></p>
<p>Community stories: closed by default, open only with cultural-authority consent. /
Histoires communautaires : fermees par defaut, ouvertes seulement avec consentement.</p>
<p>Classical toy. Offline. Zero external replication. Sparky 🦫💙 Fredericton · sparkainlpx.xyz</p>
<script>
const FACTS=__FACTS__; let lang='en', mx=0.5;
const btns=document.getElementById('btns'), out=document.getElementById('out');
FACTS.forEach(f=>{const b=document.createElement('button');
 b.textContent=f.status+' · '+f.id;
 b.onclick=()=>{out.innerHTML='<span class="chip '+f.status+'">'+f.status+'</span> '+f[lang]};
 btns.appendChild(b);});
function setLang(l){lang=l}
const cv=document.getElementById('cv'), ctx=cv.getContext('2d');
// offscreen flag (stylised, synthetic): red lion band over gold ship field
const off=document.createElement('canvas'); off.width=760; off.height=400;
const o=off.getContext('2d');
o.fillStyle='#c8102e'; o.fillRect(0,0,760,150);
o.fillStyle='#f2a900'; o.fillRect(0,150,760,250);
o.font='110px serif'; o.textAlign='center';
o.fillText('🦁',380,125); o.fillText('⛵',380,340);
let t=0;
function draw(){
 const rm=document.getElementById('rm').checked;
 t+=rm?0:0.03;
 ctx.fillStyle='#04101e'; ctx.fillRect(0,0,820,460);
 // synthetic parallax stars
 ctx.fillStyle='#7dd3fc';
 for(let i=0;i<60;i++){const x=(i*137)%820+(mx-0.5)*30*(i%3), y=(i*89)%460;
  ctx.globalAlpha=0.35+0.1*(i%3); ctx.fillRect(x,y,3,3);}
 ctx.globalAlpha=1;
 // synthetic cloth: vertical strips with sine offset, interior amplitude
 const amp=rm?0:14, strips=76, sw=760/strips;
 for(let i=0;i<strips;i++){
  const dy=Math.sin(t+i*0.35)*amp*(i/strips);
  const shade=0.82+0.18*Math.cos(t+i*0.35);
  ctx.globalAlpha=shade;
  ctx.drawImage(off,i*sw,0,sw,400,30+i*sw+(mx-0.5)*18,30+dy,sw+1,400);
 }
 ctx.globalAlpha=1;
 requestAnimationFrame(draw);
}
cv.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect();
 mx=(e.clientX-r.left)/r.width;});
draw();
</script></body></html>
""".replace("__FACTS__", facts_json)

if __name__ == "__main__":
    errs = validate_facts()
    assert not errs, errs
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "hologram.html"), "w", encoding="utf-8") as fh:
        fh.write(build_html())
    os.makedirs(os.path.join(here, "data"), exist_ok=True)
    with open(os.path.join(here, "data", "status_facts.json"), "w", encoding="utf-8") as fh:
        json.dump({"status_tags": list(STATUS_TAGS), "facts": FACTS}, fh, indent=2, ensure_ascii=False)
    print("hologram.html + data/status_facts.json written;",
          len(FACTS), "facts, tags", STATUS_TAGS)
