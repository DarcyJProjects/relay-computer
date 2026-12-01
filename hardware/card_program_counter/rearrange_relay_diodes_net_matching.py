import pcbnew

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


def footprint_id(fp):
    return str(fp.GetFPID().GetLibItemName())


def pad_net(fp, number):
    for pad in fp.Pads():
        if pad.GetNumber() == str(number):
            return str(pad.GetNetname())
    return None


def xy(fp):
    return (
        pcbnew.ToMM(fp.GetPosition().x),
        pcbnew.ToMM(fp.GetPosition().y)
    )


def distance_squared(a, b):
    ax, ay = xy(a)
    bx, by = xy(b)
    return (ax - bx) ** 2 + (ay - by) ** 2


def set_diode_reference(fp, relay, offset):
    rx, ry = xy(relay)

    target_x = rx + offset[0]
    target_y = ry + offset[1]

    ref = fp.Reference()

    ref.SetTextAngle(
        pcbnew.EDA_ANGLE(REF_TEXT_ANGLE, pcbnew.DEGREES_T)
    )

    ref.SetPosition(pos_mm(target_x, target_y))

    actual_x = pcbnew.ToMM(ref.GetPosition().x)
    actual_y = pcbnew.ToMM(ref.GetPosition().y)

    print(
        "TEXT:", fp.GetReference(),
        "| target:", (round(target_x, 3), round(target_y, 3)),
        "| actual:", (round(actual_x, 3), round(actual_y, 3))
    )


# ==========================================
# IDENTIFY FOOTPRINTS
# ==========================================

footprints = list(board.GetFootprints())

relays = [
    fp for fp in footprints
    if "Relay_SPDT_SANYOU_SRD_Series_Form_C"
    in footprint_id(fp)
]

diodes = [
    fp for fp in footprints
    if "D_DO-35_SOD27_P3.81mm_Vertical_AnodeUp"
    in footprint_id(fp)
]

small_diodes = [
    fp for fp in diodes
    if fp.GetValue() == "1N4148"
]

zener_diodes = [
    fp for fp in diodes
    if fp.GetValue() == "BZX55C30"
]

print("Relays:", len(relays))
print("1N4148:", len(small_diodes))
print("Zeners:", len(zener_diodes))


# ==========================================
# MATCH EACH 1N4148 WITH ITS ZENER
# ==========================================

zener_by_net = {}

for zener in zener_diodes:
    net = pad_net(zener, 2)
    zener_by_net.setdefault(net, []).append(zener)

diode_pairs = []

for d1 in small_diodes:

    intermediate_net = pad_net(d1, 2)
    candidates = zener_by_net.get(intermediate_net, [])

    matching = [
        z for z in candidates
        if pad_net(z, 1) == "GND"
    ]

    if len(matching) != 1:
        print("PAIR ERROR:", d1.GetReference(),
              "matching Zeners:", len(matching))
        continue

    d2 = matching[0]

    diode_pairs.append({
        "d1": d1,
        "d2": d2,
        "coil_net": pad_net(d1, 1)
    })

print("Matched diode pairs:", len(diode_pairs))


# ==========================================
# GROUP BY RELAY COIL NET
# ==========================================

relay_groups = {}
diode_groups = {}

for relay in relays:

    if pad_net(relay, 2) != "GND":
        print("WARNING:", relay.GetReference(),
              "pad 2 is not GND")

    net = pad_net(relay, 5)
    relay_groups.setdefault(net, []).append(relay)

for pair in diode_pairs:
    diode_groups.setdefault(
        pair["coil_net"], []
    ).append(pair)


# ==========================================
# MATCH RELAYS TO DIODE PAIRS
# ==========================================

assignments = []

for net, group_relays in relay_groups.items():

    group_pairs = diode_groups.get(net, [])

    if len(group_relays) != len(group_pairs):
        print(
            "SKIPPED NET:", net,
            "| relays:", len(group_relays),
            "| diode pairs:", len(group_pairs)
        )
        continue

    possibilities = []

    for relay in group_relays:
        for pair in group_pairs:
            possibilities.append((
                distance_squared(relay, pair["d1"]),
                relay,
                pair
            ))

    possibilities.sort(key=lambda item: item[0])

    used_relays = set()
    used_pairs = set()

    for distance, relay, pair in possibilities:

        r = relay.GetReference()
        d = pair["d1"].GetReference()

        if r in used_relays or d in used_pairs:
            continue

        used_relays.add(r)
        used_pairs.add(d)

        assignments.append((relay, pair))

        if len(used_relays) == len(group_relays):
            break


# ==========================================
# VALIDATE ALL ASSIGNMENTS BEFORE MOVING
# ==========================================

if len(assignments) != len(relays):
    raise RuntimeError(
        "ABORTED: Only {} of {} relays matched. "
        "Nothing was moved.".format(
            len(assignments), len(relays)
        )
    )

for relay, pair in assignments:

    if abs(relay.GetOrientationDegrees()) > 0.01:
        raise RuntimeError(
            "ABORTED: Rotated relay {}".format(
                relay.GetReference()
            )
        )

print("\nASSIGNMENTS")
print("-" * 50)

for relay, pair in assignments:
    print("{} -> {} + {}".format(
        relay.GetReference(),
        pair["d1"].GetReference(),
        pair["d2"].GetReference()
    ))


# ==========================================
# MOVE DIODE FOOTPRINTS
# RELAY FOOTPRINTS AND RELAY TEXT UNTOUCHED
# ==========================================

for relay, pair in assignments:

    d1 = pair["d1"]
    d2 = pair["d2"]

    rx, ry = xy(relay)

    d1.SetPosition(pos_mm(
        rx + D1_OFFSET[0],
        ry + D1_OFFSET[1]
    ))
    d1.SetOrientationDegrees(D1_ANGLE)

    d2.SetPosition(pos_mm(
        rx + D2_OFFSET[0],
        ry + D2_OFFSET[1]
    ))
    d2.SetOrientationDegrees(D2_ANGLE)

    print("MOVED FOOTPRINTS:", relay.GetReference())


# ==========================================
# POSITION DIODE REFERENCE TEXT
# DIRECTLY RELATIVE TO EACH RELAY
# ==========================================

print("\nDIODE REFERENCE TEXT POSITIONS")
print("-" * 50)

for relay, pair in assignments:

    set_diode_reference(
        pair["d1"], relay, D1_REF_OFFSET
    )

    set_diode_reference(
        pair["d2"], relay, D2_REF_OFFSET
    )


# ==========================================
# FINISH
# ==========================================

pcbnew.Refresh()

print("\nCompleted:", len(assignments), "relay/diode groups")
print("Relay reference text was not modified.")
print("Review the PCB before saving.")