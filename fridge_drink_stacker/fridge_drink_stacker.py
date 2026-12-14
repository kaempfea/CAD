"""Sculpted support-free FDM fridge pyramid stacker with deep circular wave cradles ("Kuhlen").

Design highlights:
- 3 deep, G1-tangent circular cylindrical cradles (R = 38.0 mm, Ø76.0 mm) that smoothly flow
  into rounded inner wave crests (R = 8.0 mm, height 23.4 mm) and rounded outer retaining lips
  (R = 3.0 mm, height 18.8 mm) — zero boxy V-facets
- Universal fit for 0.33/0.5 L cans (Ø66 mm) and 0.4-0.5 L bottles up to Ø75 mm (incl. Müller Milch)
- Soft rounded outer footprint corners (R = 12.0 mm, 219 x 178 mm — fits 220 x 220 mm beds)
- Scalloped wave-profile front & rear anti-slide stop lips (170 mm inner span) with smooth
  circular finger/bottle-neck arches
- 6 sleek pill-shaped airflow & condensation drainage cutouts in the cradle troughs
- 100% support-free FDM geometry (0% unsupported overhangs)
"""

import math
from build123d import *

# ==============================================================================
# Parametric Design Variables (mm)
# ==============================================================================
BAY_COUNT = 3
PITCH_X_MM = 75.0             # Center-to-center spacing (fits Ø74-75 mm cleanly side-by-side)
TOTAL_WIDTH_X_MM = 219.0      # Fits 220 mm FDM beds (half = 109.5 mm)
CORNER_FILLET_R_MM = 12.0     # Soft rounded outer footprint corners in XY

INNER_LENGTH_Y_MM = 170.0     # Fits 0.33 L (115 mm), Müller Milch (162 mm), 0.5 L can (168 mm)
STOP_WALL_THICKNESS_MM = 4.0  # Front & rear sculpted stop wall thickness
TOTAL_DEPTH_Y_MM = INNER_LENGTH_Y_MM + 2.0 * STOP_WALL_THICKNESS_MM  # 178.0 mm

FLOOR_THICKNESS_MM = 4.0      # Trough floor thickness at lowest point of each Kuhle
CRADLE_R_MM = 38.0            # Deep circular trough radius (Ø76.0 mm)
INNER_CREST_R_MM = 8.0        # Smooth rounded wave crest between adjacent Kuhlen
OUTER_CHEEK_R_MM = 3.0        # Smooth rounded outer cheek bullnose

STOP_CREST_EXTRA_Z_MM = 4.5   # Stop wall wave crests rise +4.5 mm above inner wave ridges
STOP_VALLEY_Z_MM = 13.0       # Minimum stop lip height at the smooth circular U-dip center
STOP_LIP_TOP_FILLET_MM = 1.2  # Soft-touch edge rounding on stop lips

AIR_SLOT_WIDTH_X_MM = 18.0    # Sleek pill-shaped airflow/condensation slots in each Kuhle
AIR_SLOT_LENGTH_Y_MM = 50.0
AIR_SLOT_Y_OFFSETS_MM = (-43.0, 43.0)

BED_CHAMFER_MM = 1.0          # Bottom outer elephant-foot chamfer

# ==============================================================================
# Exact G1-Tangent Wave Mathematics
# ==============================================================================
HALF_W = TOTAL_WIDTH_X_MM / 2.0        # 109.5 mm
HALF_D = TOTAL_DEPTH_Y_MM / 2.0        # 89.0 mm
BAY_CENTERS_X = tuple((i - (BAY_COUNT - 1) / 2.0) * PITCH_X_MM for i in range(BAY_COUNT))
# (-75.0, 0.0, +75.0)
CRADLE_CZ = FLOOR_THICKNESS_MM + CRADLE_R_MM  # 42.0 mm

# 1. Inner wave crest circle (center at X = ±PITCH_X/2, externally tangent to both adjacent cradles)
dx_inner = PITCH_X_MM / 2.0  # 37.5 mm
dist_inner = CRADLE_R_MM + INNER_CREST_R_MM  # 46.0 mm
assert dist_inner > dx_inner + 2.0, "Inner crest radius too small for tangency"
dz_inner = math.sqrt(dist_inner**2 - dx_inner**2)  # 26.641 mm
INNER_CREST_CZ = CRADLE_CZ - dz_inner              # 15.359 mm
INNER_CREST_PEAK_Z = INNER_CREST_CZ + INNER_CREST_R_MM  # 23.359 mm (19.36 mm deep Kuhlen!)

# Tangent point fraction from cradle center toward inner crest center
t_in = CRADLE_R_MM / dist_inner
in_tan_dx = dx_inner * t_in                        # 30.978 mm from cradle center
in_tan_z = CRADLE_CZ - dz_inner * t_in             # 19.992 mm

# 2. Outer cheek crest circle (outer vertical tangent at X = ±HALF_W, center at X_o = HALF_W - OUTER_CHEEK_R)
OUTER_CHEEK_CX = HALF_W - OUTER_CHEEK_R_MM         # 106.5 mm
dx_outer = OUTER_CHEEK_CX - BAY_CENTERS_X[-1]      # 31.5 mm
dist_outer = CRADLE_R_MM + OUTER_CHEEK_R_MM        # 41.0 mm
assert dist_outer > dx_outer + 2.0, "Outer cheek too wide for tangency"
dz_outer = math.sqrt(dist_outer**2 - dx_outer**2)  # 26.244 mm
OUTER_CHEEK_CZ = CRADLE_CZ - dz_outer              # 15.756 mm
OUTER_CHEEK_PEAK_Z = OUTER_CHEEK_CZ + OUTER_CHEEK_R_MM  # 18.756 mm

t_out = CRADLE_R_MM / dist_outer
out_tan_dx = dx_outer * t_out                      # 29.195 mm from outer cradle center
out_tan_z = CRADLE_CZ - dz_outer * t_out           # 17.676 mm

# Verify exact non-pinching fit for Ø66 mm cans, Ø74 mm Müller Milch, and Ø75 mm bottles
for test_dia in (66.0, 74.0, 75.0):
    r_b = test_dia / 2.0
    assert r_b < CRADLE_R_MM, f"Bottle Ø{test_dia} exceeds cradle Ø{2*CRADLE_R_MM}"
    # Bottle sits cleanly at bottom of circular Kuhle (Z_center = FLOOR_THICKNESS + r_b)
    # Check clearance to inner crest circle (center dist must exceed r_b + INNER_CREST_R)
    zb_c = FLOOR_THICKNESS_MM + r_b
    d_in_b = math.hypot(dx_inner, zb_c - INNER_CREST_CZ)
    assert d_in_b >= r_b + INNER_CREST_R_MM - 1e-4, f"Inner crest pinches Ø{test_dia}"
    d_out_b = math.hypot(dx_outer, zb_c - OUTER_CHEEK_CZ)
    assert d_out_b >= r_b + OUTER_CHEEK_R_MM - 1e-4, f"Outer cheek pinches Ø{test_dia}"


def _circle_pt(cx: float, cz: float, r: float, angle_deg: float) -> tuple[float, float]:
    rad = math.radians(angle_deg)
    return (cx + r * math.cos(rad), cz + r * math.sin(rad))


def _arc_midpoint(cx: float, cz: float, r: float, p1: tuple[float, float], p2: tuple[float, float], upper: bool) -> tuple[float, float]:
    a1 = math.atan2(p1[1] - cz, p1[0] - cx)
    a2 = math.atan2(p2[1] - cz, p2[0] - cx)
    # Choose midpoint along the shorter arc, or enforce upper/lower hemisphere
    diff = (a2 - a1 + math.pi) % (2.0 * math.pi) - math.pi
    amid = a1 + 0.5 * diff
    mid = (cx + r * math.cos(amid), cz + r * math.sin(amid))
    if upper and mid[1] < cz:
        amid += math.pi
        mid = (cx + r * math.cos(amid), cz + r * math.sin(amid))
    elif not upper and mid[1] > cz:
        amid += math.pi
        mid = (cx + r * math.cos(amid), cz + r * math.sin(amid))
    return mid


# ==============================================================================
# 1. Build Deep Sculpted 3-Wave Circular Cradle Body
# ==============================================================================
with BuildPart() as stacker_bp:
    with BuildSketch(Plane.XZ):
        with BuildLine():
            # Bottom flat base with 45 deg bed chamfers on left & right
            p_bl_bot = (-HALF_W + BED_CHAMFER_MM, 0.0)
            p_br_bot = (HALF_W - BED_CHAMFER_MM, 0.0)
            p_br_side = (HALF_W, BED_CHAMFER_MM)
            p_bl_side = (-HALF_W, BED_CHAMFER_MM)

            # Left outer cheek top-left vertical tangent & cradle tangent
            p_lo_side = (-HALF_W, OUTER_CHEEK_CZ)
            p_lo_tan = (BAY_CENTERS_X[0] - out_tan_dx, out_tan_z)
            # Right outer cheek vertical tangent & cradle tangent
            p_ro_side = (HALF_W, OUTER_CHEEK_CZ)
            p_ro_tan = (BAY_CENTERS_X[-1] + out_tan_dx, out_tan_z)

            # Left edge up to cheek circle
            Line(p_bl_bot, p_bl_side)
            Line(p_bl_side, p_lo_side)
            # Left outer cheek rounded arc (upper convex)
            ThreePointArc(
                p_lo_side,
                _arc_midpoint(-OUTER_CHEEK_CX, OUTER_CHEEK_CZ, OUTER_CHEEK_R_MM, p_lo_side, p_lo_tan, upper=True),
                p_lo_tan,
            )

            # Trace the 3 circular Kuhlen + 2 rounded inner wave crests left-to-right
            cur_pt = p_lo_tan
            for idx, cx in enumerate(BAY_CENTERS_X):
                if idx < BAY_COUNT - 1:
                    next_pt = (cx + in_tan_dx, in_tan_z)
                else:
                    next_pt = p_ro_tan
                # Deep circular Kuhle arc (lower concave!)
                ThreePointArc(
                    cur_pt,
                    (cx, FLOOR_THICKNESS_MM),  # Exact bottom of Kuhle!
                    next_pt,
                )
                cur_pt = next_pt

                if idx < BAY_COUNT - 1:
                    mid_x = 0.5 * (cx + BAY_CENTERS_X[idx + 1])
                    next_cradle_pt = (BAY_CENTERS_X[idx + 1] - in_tan_dx, in_tan_z)
                    # Smooth rounded inner wave crest (upper convex!)
                    ThreePointArc(
                        cur_pt,
                        (mid_x, INNER_CREST_PEAK_Z),
                        next_cradle_pt,
                    )
                    cur_pt = next_cradle_pt

            # Right outer cheek rounded arc (upper convex)
            ThreePointArc(
                p_ro_tan,
                _arc_midpoint(OUTER_CHEEK_CX, OUTER_CHEEK_CZ, OUTER_CHEEK_R_MM, p_ro_tan, p_ro_side, upper=True),
                p_ro_side,
            )
            Line(p_ro_side, p_br_side)
            Line(p_br_side, p_br_bot)
            Line(p_br_bot, p_bl_bot)
        make_face()
    extrude(amount=HALF_D, both=True)

    # ==========================================================================
    # 2. Scalloped Wave-Profile Front & Rear Anti-Slide Stop Lips
    # ==========================================================================
    # Smooth scalloped wave stop wall: rises to STOP_PEAK_Z at inner crests and
    # dips gracefully in circular arcs down to STOP_VALLEY_Z at each bay center!
    lip_peak_in = INNER_CREST_PEAK_Z + STOP_CREST_EXTRA_Z_MM     # ~27.86 mm
    lip_peak_out = OUTER_CHEEK_PEAK_Z + STOP_CREST_EXTRA_Z_MM    # ~23.26 mm
    # Build smooth scalloped spline-like circular wave for front & rear stop walls
    with BuildPart(mode=Mode.PRIVATE) as stop_lip_proto:
        with BuildSketch(Plane.XZ):
            with BuildLine():
                # Start bottom-left, trace up to outer cheek, wave across 3 bays, down right
                w_pts = [
                    (-HALF_W, OUTER_CHEEK_CZ),
                    (-OUTER_CHEEK_CX, lip_peak_out),
                    (BAY_CENTERS_X[0], STOP_VALLEY_Z_MM),
                    (-PITCH_X_MM / 2.0, lip_peak_in),
                    (BAY_CENTERS_X[1], STOP_VALLEY_Z_MM),
                    (PITCH_X_MM / 2.0, lip_peak_in),
                    (BAY_CENTERS_X[2], STOP_VALLEY_Z_MM),
                    (OUTER_CHEEK_CX, lip_peak_out),
                    (HALF_W, OUTER_CHEEK_CZ),
                ]
                Line((-HALF_W + BED_CHAMFER_MM, 0.0), (-HALF_W, BED_CHAMFER_MM))
                Line((-HALF_W, BED_CHAMFER_MM), w_pts[0])
                Spline(w_pts, tangents=[(0.0, 1.0), (0.0, -1.0)], tangent_scalars=(0.45, 0.45))
                Line(w_pts[-1], (HALF_W, BED_CHAMFER_MM))
                Line((HALF_W, BED_CHAMFER_MM), (HALF_W - BED_CHAMFER_MM, 0.0))
                Line((HALF_W - BED_CHAMFER_MM, 0.0), (-HALF_W + BED_CHAMFER_MM, 0.0))
            make_face()
        extrude(amount=STOP_WALL_THICKNESS_MM / 2.0, both=True)

    y_lip = HALF_D - STOP_WALL_THICKNESS_MM / 2.0  # 87.0 mm
    add(stop_lip_proto.part.located(Pos(0.0, y_lip, 0.0)))
    add(stop_lip_proto.part.located(Pos(0.0, -y_lip, 0.0)))

    # ==========================================================================
    # 3. Soft Rounded Outer Footprint Corners (R = 12 mm in XY)
    # ==========================================================================
    with BuildPart(mode=Mode.PRIVATE) as rounded_footprint_mask:
        with BuildSketch(Plane.XY):
            RectangleRounded(TOTAL_WIDTH_X_MM, TOTAL_DEPTH_Y_MM, CORNER_FILLET_R_MM)
        extrude(amount=40.0, both=True)

    add(rounded_footprint_mask.part, mode=Mode.INTERSECT)

    # ==========================================================================
    # 4. Six Sleek Pill-Shaped Airflow & Condensation Drainage Slots in Troughs
    # ==========================================================================
    with BuildPart(mode=Mode.PRIVATE) as slot_cutter:
        with BuildSketch(Plane.XY):
            for cx in BAY_CENTERS_X:
                for cy in AIR_SLOT_Y_OFFSETS_MM:
                    with Locations((cx, cy)):
                        SlotOverall(AIR_SLOT_LENGTH_Y_MM, AIR_SLOT_WIDTH_X_MM, rotation=90.0)
        extrude(amount=30.0, both=True)

    add(slot_cutter.part, mode=Mode.SUBTRACT)

part = stacker_bp.part
part.label = "Fridge_Drink_Stacker_Sculpted_3Bay"

# ==============================================================================
# Geometry & Dimensional Assertions
# ==============================================================================
bb = part.bounding_box()
assert part.is_valid, "Generated sculpted fridge stacker B-Rep must be valid"
assert len(part.solids()) == 1, f"Expected 1 solid, got {len(part.solids())}"
assert abs(bb.size.X - TOTAL_WIDTH_X_MM) < 0.1, f"Unexpected X width: {bb.size.X}"
assert abs(bb.size.Y - TOTAL_DEPTH_Y_MM) < 0.1, f"Unexpected Y depth: {bb.size.Y}"
assert bb.size.Z > INNER_CREST_PEAK_Z + 2.0, f"Unexpected Z height: {bb.size.Z}"
assert abs(bb.min.Z) < 1e-4, f"Stacker must rest flat on Z=0, got min.Z={bb.min.Z}"

result = part
