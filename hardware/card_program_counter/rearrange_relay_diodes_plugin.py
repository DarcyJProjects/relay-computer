import pcbnew
import re
import wx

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
# ACTION PLUGIN CLASS
# ==========================================
class RearrangeRelayDiodesPlugin(pcbnew.ActionPlugin):
    def defaults(self):
        self.name = "Rearrange Relay Diodes"
        self.category = "Modify PCB"
        self.description = "Positions D[2n-1] and D[2n] diodes relative to relay K[n]"
        self.show_toolbar_button = False  # Set to True if you want a top toolbar icon

    def Run(self):
        board = pcbnew.GetBoard()
        if not board:
            return

        footprints = {fp.GetReference(): fp for fp in board.GetFootprints()}
        assignments = []
        skipped = []

        # Match K[n] -> D[2n-1], D[2n]
        for ref, relay in footprints.items():
            match = re.match(r'^K(\d+)$', ref)
            if not match:
                continue
            
            n = int(match.group(1))
            d1_ref = f"D{2*n - 1}"
            d2_ref = f"D{2*n}"
            
            if d1_ref in footprints and d2_ref in footprints:
                assignments.append((relay, footprints[d1_ref], footprints[d2_ref]))
            else:
                skipped.append(f"{ref} (missing {d1_ref} or {d2_ref})")

        # Apply offsets
        for relay, d1, d2 in assignments:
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

        # Show popup summary (replaces print() since console may be closed)
        msg = f"Updated {len(assignments)} Relay -> Diode pairs."
        if skipped:
            msg += f"\n\nSkipped {len(skipped)}:\n" + "\n".join(skipped)
        wx.MessageBox(msg, "Rearrange Relay Diodes", wx.OK | wx.ICON_INFORMATION)

# Register the plugin with KiCad
RearrangeRelayDiodesPlugin().register()
