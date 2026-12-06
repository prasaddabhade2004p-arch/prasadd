Yahan apni .glb 3D model files rakho.  Phir index.html ke CONFIG me project me line add karo:
   model:"assets/models/camera.glb"
Popup me "3D View" tab aa jayega (drag = rotate, scroll = zoom, auto-rotate).

BLENDER SE EXPORT (important):
 1. Model select karo (ya poora scene).
 2. File > Export > glTF 2.0 (.glb)
 3. Format: glTF Binary (.glb)
 4. Include: Selected Objects (agar select kiya hai) | Transform: +Y Up
 5. Mesh: Apply Modifiers ON  |  Material: Export ON
 6. Compression (Draco) ON karne se file chhoti hoti hai.
 7. File size 5-15 MB ke andar rakho, warna phone par slow chalega.

NOTE: Blender ke procedural / shader-node wale materials export NAHI hote.
Sirf Principled BSDF + IMAGE textures (Substance Painter ke PBR maps: base color,
metallic, roughness, normal) export hote hain. Procedural ho to pehle Bake karo
(Cycles > Bake > Diffuse/Roughness/Normal) aur image textures se connect karo.
Zyada polygons ho to Decimate modifier se kam karo (web ke liye ~100k tris tak theek).
Double-click (file://) ke liye: python3 make_local_preview.py chalao (har naye .glb ke baad). GitHub Pages par zaroorat nahi. Ya
`python3 -m http.server` se kholo.
