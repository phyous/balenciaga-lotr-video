import json
GIRL = "a pale 20-year-old woman with a sharp jet-black chin-length blunt bob and short blunt bangs, thin dark brows, cold grey eyes, a thin blood-red silk ribbon tied around her neck as a choker"
LOOK = "35mm film photograph, high fashion editorial campaign, direct on-camera flash, Kodak Portra 800, heavy film grain, slight motion blur, candid, raw, cinematic, desaturated steel blue palette with a single blood red accent"
shots = [
 dict(id='t_courtyard', prompt=f"{LOOK}. {GIRL}, wearing an oversized grey wool cloak with a white wolf-fur mantle over black leather harness straps, standing in a blizzard in a ruined castle courtyard at night, snow on her hair, looking straight into the lens"),
 dict(id='t_close', prompt=f"{LOOK}. extreme close-up portrait of {GIRL}, snowflakes on her eyelashes, frosty breath visible in the air, harsh flash, dark night background, intense stare"),
 dict(id='t_stairs', prompt=f"{LOOK}. wide shot, {GIRL}, small figure in a crowd at the bottom of enormous white marble temple stairs, a headsman's greatsword raised at the top of the stairs, a flock of pigeons exploding into the air, medieval city, overcast"),
 dict(id='t_ladder', prompt=f"{LOOK}. {GIRL}, wearing a black leather corset over a white puff-sleeve linen shirt, sitting casually at the top of a very tall wooden ladder in a dark cavernous stone throne hall, candles below, low angle, confident smirk"),
 dict(id='t_dragons', prompt=f"{LOOK}. a woman with long platinum silver braided hair covered in black soot and ash, three tiny newborn dragons perched on her shoulders, standing in smoking embers of a pyre at dawn, ember orange glow"),
 dict(id='t_cup', prompt=f"35mm film photograph, cinematic still, a modern disposable paper coffee cup with a green logo sitting on a long medieval wooden banquet table among pewter goblets and candles, feast hall, shallow depth of field"),
]
for s in shots: s['seeds'] = [3]
json.dump(shots, open('style_test.json','w'), indent=1)
