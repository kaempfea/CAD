"""Parametric FDM 3D-printable desk holder for a 400 ml Müller Milch PET bottle.

Designed for support-free FDM printing (all overhangs <= 45 deg from vertical):
- Anti-tip wide circular base (108 mm OD) with 45 deg flared transition skirt
- Smooth 76.5 mm nominal inner bore + 4 internal anti-rattle guide ribs (75.0 mm effective bore)
- 45 deg top drop-in lead-in funnel + 1.2 mm flat top rim (3x 0.4 mm nozzle perimeters)
- Ergonomic front U-cutout (36 mm wide) with flared upper entry for gripping & label visibility
- Central 22 mm bottom ventilation/drainage hole + 6 radial floor ribs against wet-bottle suction
- 9 symmetric external tactile grip ribs along back and sides with 45 deg support-free runouts
"""

import math
from build123d import *

# ==============================================================================
# Parametric Design Variables (mm)
# ==============================================================================
BOTTLE_DIA_MM = 74.0          # Standard 400 ml Müller Milch PET bottle OD
BORE_CLEARANCE_DIA_MM = 2.5   # Nominal bore clearance (+1.25 mm radial)
RIB_CLEARANCE_DIA_MM = 1.0    # Effective clearance across internal guide ribs (+0.5 mm radial)

WALL_THICKNESS_MM = 4.0       # 10x 0.4 mm nozzle perimeters
FLOOR_THICKNESS_MM = 5.0      # Rigid flat base floor
TOTAL_HEIGHT_MM = 96.0        # ~59% of 162 mm bottle height (above CoG, easy grip)

BASE_OUTER_DIA_MM = 108.0     # Wide anti-tip base (~1.46x bottle OD)
BASE_RIM_HEIGHT_MM = 8.0      # Vertical outer base rim height
BASE_CHAMFER_MM = 1.5         # Bottom 45 deg elephant-foot relief

TOP_FUNNEL_MM = 2.0           # Internal 45 deg bottle lead-in chamfer
TOP_OUTER_CHAMFER_MM = 0.8    # Outer 45 deg top rim bevel

DRAIN_HOLE_DIA_MM = 22.0      # Central bottom vent & condensation drainage hole
DRAIN_TOP_CHAMFER_MM = 1.0
DRAIN_BOT_CHAMFER_MM = 0.8

FLOOR_RIB_COUNT = 6           # Radial condensation/anti-vacuum ribs on floor
FLOOR_RIB_HEIGHT_MM = 1.5
FLOOR_RIB_BASE_W_MM = 3.6
FLOOR_RIB_TOP_W_MM = 2.4

GUIDE_RIB_ANGLES_DEG = (0.0, 180.0, 240.0, 300.0)  # Away from +Y (90 deg) front cutout
GUIDE_RIB_WIDTH_MM = 4.0
GUIDE_RIB_TOP_Z_MM = 91.0

GRIP_RIB_ANGLES_DEG = (0.0, 30.0, 150.0, 180.0, 210.0, 240.0, 270.0, 300.0, 330.0)
GRIP_RIB_PROTRUSION_MM = 1.4
GRIP_RIB_WIDTH_MM = 3.6
GRIP_RIB_BOT_Z_MM = 20.0
GRIP_RIB_TOP_Z_MM = 91.0

CUTOUT_WIDTH_MM = 36.0        # Front (+Y) ergonomic grip & label-viewing slot width
CUTOUT_BOTTOM_Z_MM = 28.0     # Stays above flared anti-tip base skirt
CUTOUT_FLARE_START_Z_MM = 88.0

# Decorative 5-petal flower cutouts (positioned in clear bays between ribs)
ENABLE_FLOWER_CUTOUTS = True
FLOWER_PETAL_COUNT = 5
FLOWER_CENTER_R_MM = 2.6
FLOWER_PETAL_OFFSET_MM = 3.75
FLOWER_PETAL_R_MM = 2.55      # Total flower OD = 2 * (3.75 + 2.55) = 12.6 mm
FLOWER_VALLEY_FILLET_MM = 0.6 # Smooth rounded valleys (no sharp cusps for FDM)
FLOWER_PLACEMENTS = (
    # Lower tier (Z = 38 mm) - left/right symmetric across Y-axis
    (15.0, 38.0),
    (165.0, 38.0),
    (225.0, 38.0),
    (315.0, 38.0),
    # Middle tier (Z = 55 mm) - staggered alternating bays
    (195.0, 55.0),
    (255.0, 55.0),
    (285.0, 55.0),
    (345.0, 55.0),
    # Upper tier (Z = 72 mm) - left/right symmetric across Y-axis
    (15.0, 72.0),
    (165.0, 72.0),
    (225.0, 72.0),
    (315.0, 72.0),
)

# Derived radii
INNER_R = (BOTTLE_DIA_MM + BORE_CLEARANCE_DIA_MM) / 2.0      # 38.25 mm
GUIDE_INNER_R = (BOTTLE_DIA_MM + RIB_CLEARANCE_DIA_MM) / 2.0 # 37.50 mm
CUP_OUTER_R = INNER_R + WALL_THICKNESS_MM                    # 42.25 mm
BASE_OUTER_R = BASE_OUTER_DIA_MM / 2.0                       # 54.00 mm
DRAIN_R = DRAIN_HOLE_DIA_MM / 2.0                            # 11.00 mm
SKIRT_TOP_Z = BASE_RIM_HEIGHT_MM + (BASE_OUTER_R - CUP_OUTER_R)  # 19.75 mm (exact 45 deg)

# Sanity assertions on derived parameters
assert SKIRT_TOP_Z < CUTOUT_BOTTOM_Z_MM - 5.0, "Cutout must stay clear above flared base skirt"
assert CUP_OUTER_R - TOP_OUTER_CHAMFER_MM > INNER_R + TOP_FUNNEL_MM + 0.8, "Top flat rim must be >= 0.8 mm"

# ==============================================================================
# 1. Revolved Main Cup & Anti-Tip Base
# ==============================================================================
with BuildPart() as holder_bp:
    with BuildSketch(Plane.XZ) as profile_sk:
        with BuildLine():
            Polyline(
                (DRAIN_R + DRAIN_BOT_CHAMFER_MM, 0.0),
                (BASE_OUTER_R - BASE_CHAMFER_MM, 0.0),
                (BASE_OUTER_R, BASE_CHAMFER_MM),
                (BASE_OUTER_R, BASE_RIM_HEIGHT_MM),
                (CUP_OUTER_R, SKIRT_TOP_Z),
                (CUP_OUTER_R, TOTAL_HEIGHT_MM - TOP_OUTER_CHAMFER_MM),
                (CUP_OUTER_R - TOP_OUTER_CHAMFER_MM, TOTAL_HEIGHT_MM),
                (INNER_R + TOP_FUNNEL_MM, TOTAL_HEIGHT_MM),
                (INNER_R, TOTAL_HEIGHT_MM - TOP_FUNNEL_MM),
                (INNER_R, FLOOR_THICKNESS_MM + 1.5),
                (INNER_R - 1.5, FLOOR_THICKNESS_MM),
                (DRAIN_R + DRAIN_TOP_CHAMFER_MM, FLOOR_THICKNESS_MM),
                (DRAIN_R, FLOOR_THICKNESS_MM - DRAIN_TOP_CHAMFER_MM),
                (DRAIN_R, DRAIN_BOT_CHAMFER_MM),
                close=True,
            )
        make_face()
    revolve(axis=Axis.Z, revolution_arc=360.0)

    # ==========================================================================
    # 2. Six Radial Floor Condensation / Anti-Vacuum Ribs (Z = 5.0 .. 6.5 mm)
    # ==========================================================================
    rib_r_start = DRAIN_R + DRAIN_TOP_CHAMFER_MM + 1.5  # 13.5 mm
    rib_r_end = INNER_R + 1.5                           # 39.75 mm (embedded in wall)
    with BuildPart(mode=Mode.PRIVATE) as floor_rib_proto:
        with BuildSketch(Plane.YZ.offset(rib_r_start)):
            with BuildLine():
                Polyline(
                    (-FLOOR_RIB_BASE_W_MM / 2.0, FLOOR_THICKNESS_MM - 0.5),
                    (FLOOR_RIB_BASE_W_MM / 2.0, FLOOR_THICKNESS_MM - 0.5),
                    (FLOOR_RIB_BASE_W_MM / 2.0, FLOOR_THICKNESS_MM),
                    (FLOOR_RIB_TOP_W_MM / 2.0, FLOOR_THICKNESS_MM + FLOOR_RIB_HEIGHT_MM),
                    (-FLOOR_RIB_TOP_W_MM / 2.0, FLOOR_THICKNESS_MM + FLOOR_RIB_HEIGHT_MM),
                    (-FLOOR_RIB_BASE_W_MM / 2.0, FLOOR_THICKNESS_MM),
                    close=True,
                )
            make_face()
        extrude(amount=rib_r_end - rib_r_start)

    for i in range(FLOOR_RIB_COUNT):
        angle_deg = i * (360.0 / FLOOR_RIB_COUNT) + 30.0
        add(floor_rib_proto.part.located(Rot(0, 0, angle_deg)))

    # ==========================================================================
    # 3. Four Internal Anti-Rattle Guide Ribs (effective bore = 75.0 mm)
    # ==========================================================================
    guide_protrusion = INNER_R - GUIDE_INNER_R  # 0.75 mm
    guide_r_back = INNER_R + 1.5                # 39.75 mm (embedded in wall)
    with BuildPart(mode=Mode.PRIVATE) as guide_rib_proto:
        with BuildSketch(Plane.XZ):
            with BuildLine():
                Polyline(
                    (GUIDE_INNER_R, FLOOR_THICKNESS_MM - 0.5),
                    (guide_r_back, FLOOR_THICKNESS_MM - 0.5),
                    (guide_r_back, GUIDE_RIB_TOP_Z_MM),
                    (INNER_R, GUIDE_RIB_TOP_Z_MM),
                    (GUIDE_INNER_R, GUIDE_RIB_TOP_Z_MM - guide_protrusion),
                    close=True,
                )
            make_face()
        extrude(amount=GUIDE_RIB_WIDTH_MM / 2.0, both=True)

    for ang in GUIDE_RIB_ANGLES_DEG:
        add(guide_rib_proto.part.located(Rot(0, 0, ang)))

    # ==========================================================================
    # 4. Nine External Tactile Grip Ribs (45 deg support-free runouts)
    # ==========================================================================
    grip_r_back = CUP_OUTER_R - 1.5
    grip_r_outer = CUP_OUTER_R + GRIP_RIB_PROTRUSION_MM
    with BuildPart(mode=Mode.PRIVATE) as grip_rib_proto:
        with BuildSketch(Plane.XZ):
            with BuildLine():
                Polyline(
                    (grip_r_back, GRIP_RIB_BOT_Z_MM - 1.5),
                    (CUP_OUTER_R, GRIP_RIB_BOT_Z_MM),
                    (grip_r_outer, GRIP_RIB_BOT_Z_MM + GRIP_RIB_PROTRUSION_MM),
                    (grip_r_outer, GRIP_RIB_TOP_Z_MM - GRIP_RIB_PROTRUSION_MM),
                    (CUP_OUTER_R, GRIP_RIB_TOP_Z_MM),
                    (grip_r_back, GRIP_RIB_TOP_Z_MM),
                    close=True,
                )
            make_face()
        extrude(amount=GRIP_RIB_WIDTH_MM / 2.0, both=True)

    for ang in GRIP_RIB_ANGLES_DEG:
        add(grip_rib_proto.part.located(Rot(0, 0, ang)))

    # ==========================================================================
    # 5. Front Ergonomic Grip & Label-Viewing U-Cutout (+Y Side, 0 deg Overhang)
    # ==========================================================================
    half_w = CUTOUT_WIDTH_MM / 2.0                       # 18.0 mm
    arc_center_z = CUTOUT_BOTTOM_Z_MM + half_w           # 46.0 mm
    flare_dz = (TOTAL_HEIGHT_MM + 2.0) - CUTOUT_FLARE_START_Z_MM  # 10.0 mm
    top_half_w = half_w + flare_dz                       # 28.0 mm (exact 45 deg flare)

    with BuildPart(mode=Mode.PRIVATE) as cutout_cutter:
        with BuildSketch(Plane.XZ):
            with BuildLine():
                l1 = ThreePointArc(
                    (-half_w, arc_center_z),
                    (0.0, CUTOUT_BOTTOM_Z_MM),
                    (half_w, arc_center_z),
                )
                l2 = Line((half_w, arc_center_z), (half_w, CUTOUT_FLARE_START_Z_MM))
                l3 = Line((half_w, CUTOUT_FLARE_START_Z_MM), (top_half_w, TOTAL_HEIGHT_MM + 2.0))
                l4 = Line((top_half_w, TOTAL_HEIGHT_MM + 2.0), (-top_half_w, TOTAL_HEIGHT_MM + 2.0))
                l5 = Line((-top_half_w, TOTAL_HEIGHT_MM + 2.0), (-half_w, CUTOUT_FLARE_START_Z_MM))
                l6 = Line((-half_w, CUTOUT_FLARE_START_Z_MM), (-half_w, arc_center_z))
            make_face()
        # Plane.XZ normal is -Y, so extrude in -normal direction (+Y) to cut only the front wall
        extrude(amount=-60.0)

    add(cutout_cutter.part, mode=Mode.SUBTRACT)

    # ==========================================================================
    # 6. Decorative 5-Petal Flower Through-Cutouts (Between Ribs, FDM-Friendly)
    # ==========================================================================
    if ENABLE_FLOWER_CUTOUTS:
        # Build one reusable 2D flower face in XY with top petal pointing along +Y
        with BuildSketch(Plane.XY, mode=Mode.PRIVATE) as flower_sk:
            Circle(FLOWER_CENTER_R_MM)
            for k in range(FLOWER_PETAL_COUNT):
                theta = math.radians(90.0 + k * (360.0 / FLOWER_PETAL_COUNT))
                px = FLOWER_PETAL_OFFSET_MM * math.cos(theta)
                py = FLOWER_PETAL_OFFSET_MM * math.sin(theta)
                with Locations((px, py)):
                    Circle(FLOWER_PETAL_R_MM)
            # Round the concave valley junctions between adjacent petals
            if FLOWER_VALLEY_FILLET_MM > 0.0 and len(flower_sk.vertices()) > 0:
                fillet(flower_sk.vertices(), radius=FLOWER_VALLEY_FILLET_MM)

        # Extrude a single flower punch centered along +Z (radial outward after placement)
        with BuildPart(mode=Mode.PRIVATE) as flower_punch_proto:
            add(flower_sk.sketch)
            extrude(amount=30.0)

        for ang_deg, z_mm in FLOWER_PLACEMENTS:
            rad_ang = math.radians(ang_deg)
            rad_dir = Vector(math.cos(rad_ang), math.sin(rad_ang), 0.0)
            tan_dir = Vector(-math.sin(rad_ang), math.cos(rad_ang), 0.0)
            # Plane with x=tangent, y=world +Z (up), z=radial outward starting at R=25 mm
            punch_plane = Plane(
                origin=(25.0 * rad_dir.X, 25.0 * rad_dir.Y, z_mm),
                x_dir=tan_dir,
                z_dir=rad_dir,
            )
            add(flower_punch_proto.part.located(punch_plane.location), mode=Mode.SUBTRACT)

part = holder_bp.part
part.label = "MuellerMilch_DeskHolder"

# ==============================================================================
# Geometry & Dimensional Assertions
# ==============================================================================
bb = part.bounding_box()
assert part.is_valid, "Generated holder B-Rep solid must be valid"
assert len(part.solids()) == 1, f"Expected 1 solid, got {len(part.solids())}"
assert abs(bb.size.X - BASE_OUTER_DIA_MM) < 0.1, f"Unexpected X span: {bb.size.X}"
assert abs(bb.size.Y - BASE_OUTER_DIA_MM) < 0.1, f"Unexpected Y span: {bb.size.Y}"
assert abs(bb.size.Z - TOTAL_HEIGHT_MM) < 0.1, f"Unexpected Z height: {bb.size.Z}"
assert abs(bb.min.Z) < 1e-4, f"Base must rest flat on Z=0, got min.Z={bb.min.Z}"

result = part
