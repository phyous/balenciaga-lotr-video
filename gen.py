#!/usr/bin/env python3
"""Batch stills with Z-Image Turbo (model loaded once). gen.py shots.json [id ...]  → img/<id>_<seed>.png, skips existing."""
import json, os, sys, time
from mflux.models.common.resolution.config_resolution import ConfigResolution
from mflux.models.z_image.variants.z_image import ZImage
shots = json.load(open(sys.argv[1])); only = set(sys.argv[2:])
OUT = os.environ.get('OUT', 'img'); os.makedirs(OUT, exist_ok=True)
todo = [(s, seed) for s in shots if not only or s['id'] in only for seed in s.get('seeds', [1])
        if not os.path.exists(f"{OUT}/{s['id']}_{seed}.png")]
print(len(todo), 'images to make', flush=True)
if not todo: sys.exit()
model = ZImage(model_config=ConfigResolution.resolve_restricted('z-image-turbo', 'z-image-turbo', model_path=None), quantize=8, model_path=None)
for s, seed in todo:
    t = time.time()
    img = model.generate_image(seed=seed, prompt=s['prompt'], width=s.get('w', 1664), height=s.get('h', 928), guidance=0.0,
                               image_path=None, num_inference_steps=s.get('steps', 9), image_strength=None, scheduler=None,
                               negative_prompt=None, pid_decode=False, pid_degrade_sigma=None) if False else \
          model.generate_image(seed=seed, prompt=s['prompt'], width=s.get('w', 1664), height=s.get('h', 928), num_inference_steps=s.get('steps', 9))
    img.save(path=f"{OUT}/{s['id']}_{seed}.png")
    print(f"{s['id']}_{seed} {time.time()-t:.0f}s", flush=True)
