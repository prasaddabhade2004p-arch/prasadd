PRASAD PORTFOLIO — kaise badlein
Sab kuch index.html ke neeche "CONFIG" block me hai.

3D projects  -> work3d list (sirf 3D ke renders yahan)
VFX shots    -> workVfx list (sirf VFX yahan). Ek item ka example:
   {title:"Shot name", desc:"Kya kiya", tools:["Nuke"],
    image:"assets/work/shot-after.jpg",      // final result
    before:"assets/work/shot-before.jpg",    // optional: dene par before/after slider aata hai
    video:"assets/work/shot.mp4",            // optional: dene par video chalta hai
    link:""}
Video edits  -> workVideo list. YouTube/Vimeo link: embed:"https://youtube.com/watch?v=..."  YA  video:"assets/work/edit.mp4" + image: thumbnail
Software     -> tools list (Blender, Nuke, Substance Painter... naya add kar sakte ho)
Images       -> assets/work/ folder me rakho
Social links -> socials list. Journey -> timeline list (khali ho to section chhupa rehta hai)
Contact form prasaddabhade2004.p@gmail.com par jata hai (pehli baar activation mail confirm karo).

3D VIEWER: assets/models/README.txt dekho (Blender se .glb export karke project me model:"assets/models/naam.glb" likho).

DOUBLE-CLICK PREVIEW: naya .glb rakhne ke baad  python3 make_local_preview.py  chalao (assets/models/*.glb.js banti hain). GitHub par ye .js files bina kaam ki hain, delete kar sakte ho.

LIGHTING (HDRI): assets/studio.hdr se viewer ki roshni aur reflections aati hain. Doosri HDRI lagani ho to usi naam (.hdr, ~1024x512) se replace karo, phir make_local_preview.py chalao.

SHOWREEL: assets/work/showreel.mp4 (VFX section). Naya reel: file replace karo, poster ke liye assets/work/showreel-poster.jpg badlo.
CONTACT: form AJAX se jata hai aur success animation dikhta hai. Pehli baar FormSubmit ka activation mail confirm karna zaroori hai.
