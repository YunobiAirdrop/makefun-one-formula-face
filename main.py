import os

ENTRY = """SAME-FACE FORMULA: edit {slots} only
FACE LOCK: Nadia,29,heart face,jaw 0.72×cheekbones; almond eyes 32mm apart(=1 eye-width),left 1mm lower; brows 4mm above lids; nose tip+8°; lips 1:1.6; 2mm mole 6mm below LEFT mouth corner; 9mm scar thru RIGHT brow tail; olive #B07A52,pores visible; black centre-part hair,collarbone.
TEMPLATE:"Nadia [FACE LOCK],{POSE=3/4 left,chin-5°,gaze lens} {WARDROBE=indigo batik} {SCENE=rainy neon alley} {CAMERA=85mm f/2,head 55% frame},key left 45°,4300K,key:rim 3:1,teal rim #2E7F86,palette#2B3A8F/#E8A33D/#6B7A3F only,grain" seed731947,CFG5.5,28steps,face-ref 0.85.NEG:other person,mole right,beauty filter,6 fingers,text.
SCENES:1 mole+scar,batik,alley 2 same,kebaya,terrace dawn 3 same,blazer,night train—all 4300K key-left,teal rim,85mm.
CHECK:□mole-left+scar-right?→ref→0.92 same seed □eye-gap 0.9–1.1 widths?→"32mm spacing" first □key-left 4300±200K?→cut scene-light words □3 hexes,no magenta?→offender→NEG □pores,5 fingers?→CFG→4.8.New face:swap FACE LOCK only."""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
