import os

ENTRY = """Santal 33 at the Kitchen Table (100 g, beginner)
Inspired by Santal 33's sandalwood, cardamom, iris, violet, ambrox, leather, papyrus and cedar; buy ready accords.
Ingredients (100 g): perfumer's alcohol 82.0 g; sandalwood accord 5.0 g; cedarwood oil 2.5 g; ambrox 10% solution 2.0 g; iris accord 1.5 g; papyrus accord 1.3 g; leather accord 1.2 g; violet accord 0.8 g; cardamom oil 0.7 g; dipropylene glycol 3.0 g.
Method: 1) In a clean glass bottle, mix dipropylene glycol, ambrox, iris, violet, leather and papyrus accords and cardamom oil; swirl until clear. 2) Add sandalwood accord and cedarwood oil; swirl. 3) Add alcohol, cap, shake gently a minute, label and date it. 4) Macerate 4 weeks in a cool, dark cupboard, shaking weekly. Rest 48 hours, decant into a spray bottle, leaving sediment behind.
Safety: patch-test first: spray a little on your inner elbow, wait 24 hours, and do not use it if redness, itching or burning appears. Keep from eyes, flames and children; never on broken skin."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
