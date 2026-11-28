#!/usr/bin/env python3
"""cast_motion.py <name> [thr_m=0.12] : numeric motion check of the CAST (fix pass 2, Chicago 2026-11-27).
Bundles src/videos/<name>/{story,cast}.ts with esbuild, runs stage(id, t, cam) for EVERY frame in node (no render) and
logs each character's world position. Flags (1) a jump > thr metres between consecutive frames of one shot (teleport;
30 fps walking is ~0.05 m/f), (2) a named character popping in / out mid-shot. Positions are card FEET: check walks
against rails / walls by eye with the printed path. Single stills cannot show any of this (the user caught a stair
teleport + a walk through a rail after two verifier PASSes)."""
import json, os, subprocess, sys, tempfile
name = sys.argv[1]; thr = float(sys.argv[2]) if len(sys.argv) > 2 else 0.12
src = os.path.abspath(f"src/videos/{name}")
entry = f"""
import {{ cutIn }} from "{src}/story";
import {{ SHOTS, camAt, FPS }} from "{src}/story";
import {{ stage }} from "{src}/cast";
import * as THREE from "three";
const out: any[] = [];
for (const s of SHOTS) for (let f = s.a; f < s.b; f++) {{
  const c = camAt(s.id, f), pos = new THREE.Vector3(...c.pos), look = new THREE.Vector3(...c.look);
  const fwd = look.clone().sub(pos).normalize(), right = fwd.clone().cross(new THREE.Vector3(0, 1, 0)).normalize(), up = right.clone().cross(fwd);
  let st: any; try {{ st = stage(s.id, f / FPS, {{ pos, right, up }} as any); }} catch (e) {{ out.push({{ f, err: String(e).slice(0, 120) }}); continue; }}
  out.push({{ f, id: s.id, cut: cutIn(s.id, f - 1, f), p: st.places.filter((q: any) => q.key).map((q: any) => {{
    const v = new THREE.Vector3(q.x, q.y + 0.9, q.z).sub(pos), zc = v.dot(fwd), th = Math.tan((c.fov * Math.PI) / 360);
    const sx = v.dot(right) / (zc * th * 9 / 16), sy = v.dot(up) / (zc * th);
    return [String(q.key).split("|")[1], +q.x.toFixed(3), +q.y.toFixed(3), +q.z.toFixed(3), zc > 0 && Math.abs(sx) < 1.15 && Math.abs(sy) < 1.15 ? +(1.8 / (zc * th)).toFixed(2) : 0];
  }}) }});
}}
console.log(JSON.stringify(out));
"""
d = tempfile.mkdtemp(dir=".cache")
open(f"{d}/e.ts", "w").write(entry)
subprocess.run(["npx", "esbuild", f"{d}/e.ts", "--bundle", "--platform=node", "--format=esm", f"--outfile={d}/e.mjs", "--log-level=error",
                "--loader:.png=empty", "--loader:.jpg=empty"], check=True)
stub = "globalThis.document={createElement:()=>({getContext:()=>new Proxy({},{get:()=>()=>({addColorStop(){}})}),width:0,height:0})};globalThis.window=globalThis;"
open(f"{d}/run.mjs", "w").write(stub + f"\nawait import('./e.mjs');")
r = subprocess.run(["node", f"{d}/run.mjs"], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr[-1500:])
rows = json.loads(r.stdout.strip().splitlines()[-1])
errs = [x for x in rows if "err" in x]
if errs: print("stage errors:", errs[:3])
prev, flags, pops = None, [], []
for x in rows:
    if "err" in x: prev = None; continue
    if prev and prev["id"] == x["id"] and not x.get("cut"):
        for k, *p in x["p"]:
            vis = p[3]; p = p[:3]
            cands = [q for q in prev["p"] if q[0] == k]
            if not cands:
                if not k.startswith("w") and vis: pops.append((x["f"], k, "in", vis))
                continue
            if len(cands) != sum(1 for q in x["p"] if q[0] == k): continue  # shared key + cull: a pop, not a jump
            dmin = min(((p[0]-q[1])**2 + (p[1]-q[2])**2 + (p[2]-q[3])**2) ** 0.5 for q in cands)
            if dmin > thr and vis: flags.append((x["f"], k, round(dmin, 2), p))
        for q in prev["p"]:
            if q[0] not in [p[0] for p in x["p"]] and not q[0].startswith("w") and q[4]: pops.append((x["f"], q[0], "out", q[4]))
    prev = x
print("camera cut frames (skipped):", [x["f"] for x in rows if x.get("cut")])
print(f"{len(rows)} frames; jumps > {thr} m: {len(flags)}; named pop in/out mid-shot: {len(pops)}")
for f in flags[:40]: print("JUMP f%d %s %.2f m -> %s" % f)
for p in pops[:40]: print("POP  f%d %s %s (on screen, height %.2f of half-frame)" % p)
