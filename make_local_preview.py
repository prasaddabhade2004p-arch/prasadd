# Double-click se (file://) 3D model + lighting dikhane ke liye helper.
# Naya .glb (assets/models/) ya .hdr (assets/) rakhne ke baad chalao:  python3 make_local_preview.py
# (GitHub Pages / hosting par iski zaroorat nahi — wahan files seedha chalti hain.)
import base64, glob, os
root = os.path.dirname(os.path.abspath(__file__))
pats = [("assets/models/*.glb", "model/gltf-binary"), ("assets/*.hdr", "application/octet-stream")]
for pat, mime in pats:
    for f in glob.glob(os.path.join(root, pat.replace("/", os.sep))):
        rel = pat.rsplit("/", 1)[0] + "/" + os.path.basename(f)
        b64 = base64.b64encode(open(f, "rb").read()).decode()
        open(f + ".js", "w").write("window.__GLB=window.__GLB||{};window.__GLB['%s']='data:%s;base64,%s';" % (rel, mime, b64))
        print("made", rel + ".js")
