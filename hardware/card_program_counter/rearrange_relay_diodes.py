# To run in KiCad: Tools / Scripting Console. Run: exec(open(r"C:\Users\darcy\OneDrive\Documents\GitHub\relay-computer\hardware\card_program_counter\rearrange_relay_diodes.py").read())

import pcbnew
import re

board = pcbnew.GetBoard()

# ==========================================
# MEASURED OFFSETS (mm)
# ==========================================

D1_OFFSET = (-3.50, -5.45)
D2_OFFSET = (-3.50, 5.55)

D1_ANGLE = -90
D2_ANGLE = 90

# Reference text positions RELATIVE TO THE RELAY
D1_REF_OFFSET = (-5.80, -3.545)
D2_REF_OFFSET = (-5.80, 3.645)

REF_TEXT_ANGLE = 90

# ==========================================
# HELPERS
# ==========================================

def pos_mm(x, y):
    return pcbnew.VECTOR2I(
        pcbnew.FromMM(x),
        pcbnew.FromMM(y)
    )

def xy(fp):
    return (
        pcbnew.ToMM(fp.GetPosition().x),
        pcbnew.ToMM(fp.GetPosition().y)
    )

def set_diode_reference(fp, relay, offset):
    rx, ry = xy(relay)

    target_x = rx + offset[0]
    target_y = ry + offset[1]

    ref = fp.Reference()
    ref.SetTextAngle(pcbnew.EDA_ANGLE(REF_TEXT_ANGLE, pcbnew.DEGREES_T))
    ref.SetPosition(pos_mm(target_x, target_y))

# ==========================================
# MATCH BY REFERENCE DESIGNATOR MATH
# K[n] -> D[2n-1], D[2n]
# ==========================================

footprints = {fp.GetReference(): fp for fp in board.GetFootprints()}
assignments = []

# Find all relays starting with 'K' followed by numbers
for ref, relay in footprints.items():
    match = re.match(r'^K(\d+)$', ref)
    if not match:
        continue
    
    n = int(match.group(1))
    
    d1_ref = f"D{2*n - 1}"
    d2_ref = f"D{2*n}"
    
    if d1_ref in footprints and d2_ref in footprints:
        d1 = footprints[d1_ref]
        d2 = footprints[d2_ref]
        assignments.append((relay, {"d1": d1, "d2": d2}))
    else:
        print(f"Skipping {ref}: Could not find both {d1_ref} and {d2_ref} on the board.")

print(f"\nFound {len(assignments)} valid Relay -> Diode pairs using Reference Designator math.")
print("-" * 50)

# ==========================================
# APPLY OFFSETS
# ==========================================

for relay, pair in assignments:
    d1 = pair["d1"]
    d2 = pair["d2"]
    
    rx, ry = xy(relay)

    # Move D1 (1N4148)
    d1.SetPosition(pos_mm(rx + D1_OFFSET[0], ry + D1_OFFSET[1]))
    d1.SetOrientationDegrees(D1_ANGLE)

    # Move D2 (Zener)
    d2.SetPosition(pos_mm(rx + D2_OFFSET[0], ry + D2_OFFSET[1]))
    d2.SetOrientationDegrees(D2_ANGLE)

    # Move Reference Text
    set_diode_reference(d1, relay, D1_REF_OFFSET)
    set_diode_reference(d2, relay, D2_REF_OFFSET)

pcbnew.Refresh()

print("\nCompleted.")
print("Review the PCB before saving.")