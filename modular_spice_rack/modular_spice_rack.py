"""Parametric interlocking 3-tier modular spice rack ("Steckbares 3-Stufen-Gewürzregal").

Designed for EVERY 200 EUR FDM printer (including 180 x 180 mm Bambu Lab A1 mini):
- Compact printable footprint: 154.5 x 164.0 x 68.0 mm (core width 150.0 mm + 4.5 mm dovetail)
- Infinitely expandable side-by-side via dual vertical sliding dovetail joints (0.25 mm FDM fit)
  with no loose clips or fasteners required
- 3 stepped open tiers (Tier 1: Z=6 mm, Tier 2: Z=34 mm, Tier 3: Z=62 mm; 28 mm rise per step)
  with scalloped front retaining lips for full label visibility & universal jar fit (round & square)
- Lightweight, rock-solid 45-deg vaulted arch piers under Tiers 2 & 3 -> 100% support-free upright FDM print
- Built-in OpenCASCADE 2-module assembly verification proving 0.0 mm^3 collision and clean slide fit
"""

import math
from pathlib import Path
from build123d import *

# ==============================================================================
# Parametric Design Variables (mm)
# ==============================================================================
MODULE_WIDTH_X_MM = 150.0      # Core pitch when modules are clicked together (fits 3x Ø45-48 mm jars/tier)
TIER_DEPTHS_Y_MM = (54.5, 54.5, 55.0)  # Total depth = 164.0 mm (<= 165 mm for 180 mm printers!)
TOTAL_DEPTH_Y_MM = sum(TIER_DEPTHS_Y_MM)

TIER_DECK_Z_MM = (6.0, 34.0, 62.0)     # 28.0 mm vertical step rise -> crisp label visibility
DECK_THICKNESS_MM = 4.0                # Rigid flat shelf deck above vaulted arches
LIP_THICKNESS_MM = 3.0                 # Front & rear retaining rail thickness
LIP_MAX_H_MM = 6.0                     # Rail height at ends/piers
LIP_MIN_H_MM = 3.5                     # Gentle scalloped dip height across jar bays

OUTER_WALL_T_MM = 9.0                  # Thick outer walls to house 4.8 mm female dovetail + 4.2 mm backing
INNER_PIER_T_MM = 6.0                  # Two sleek internal vaulted piers
ARCH_BAY_COUNT = 3                     # 3 vaulted 45-deg arch bays across the 132 mm inner span
REAR_WALL_T_MM = 4.0                   # Rear stiffening tie apron

# Dual vertical sliding dovetail interlock (Male on +X, Female on -X)
DOVETAIL_DEPTH_MM = 4.5                # Male protrusion from X = +MODULE_WIDTH/2
DOVETAIL_NECK_W_MM = 9.0               # Male neck width along Y
DOVETAIL_HEAD_W_MM = 13.5              # Male head width along Y (~63.4 deg strong dovetail angle)
DOVETAIL_CLEARANCE_MM = 0.25           # Per-flank FDM sliding clearance
DOVETAIL_TIP_CLEAR_MM = 0.35           # Extra pocket depth at dovetail tip
DOVETAIL_STATIONS = (
    # (y_center_mm, height_z_mm)
    (82.0, TIER_DECK_Z_MM[1]),         # Under Tier 2 (Z = 0 .. 34 mm)
    (138.0, TIER_DECK_Z_MM[2]),        # Under Tier 3 (Z = 0 .. 62 mm)
)

GROOVE_DEPTH_MM = 0.6                  # Subtle anti-slip deck grooves (2 per tier)
GROOVE_WIDTH_MM = 2.0
BED_CHAMFER_MM = 0.8                   # Subtle elephant-foot relief

# Matching flush end caps covering exposed outer dovetails (-X slots & +X tenons)
END_CAP_THICKNESS_MM = 8.5             # 8.5 mm -> 3.65 mm solid skin behind 4.85 mm female slot
END_CAP_OUTER_CHAMFER_MM = 1.8         # Clean 45 deg finished outer perimeter bevel

# Derived constants
HALF_W = MODULE_WIDTH_X_MM / 2.0       # 75.0 mm
Y1 = TIER_DEPTHS_Y_MM[0]               # 54.5 mm
Y2 = Y1 + TIER_DEPTHS_Y_MM[1]          # 109.0 mm
Y3 = TOTAL_DEPTH_Y_MM                  # 164.0 mm
Z1, Z2, Z3 = TIER_DECK_Z_MM

INNER_SPAN_X = MODULE_WIDTH_X_MM - 2.0 * OUTER_WALL_T_MM  # 132.0 mm
ARCH_BAY_W = (INNER_SPAN_X - (ARCH_BAY_COUNT - 1) * INNER_PIER_T_MM) / ARCH_BAY_COUNT  # 40.0 mm
ARCH_RISE = ARCH_BAY_W / 2.0           # 20.0 mm (exact 45 deg self-supporting pointed arch!)
assert Z2 - DECK_THICKNESS_MM > ARCH_RISE + 4.0, "Tier 2 arch must fit below Tier 2 deck"
assert Z3 - DECK_THICKNESS_MM > ARCH_RISE + 20.0, "Tier 3 arch must fit below Tier 3 deck"

# Compute exact perpendicular-offset female dovetail profile dimensions
_flank_dx = DOVETAIL_DEPTH_MM
_flank_dy = (DOVETAIL_HEAD_W_MM - DOVETAIL_NECK_W_MM) / 2.0  # 2.25 mm
_hyp = math.hypot(_flank_dx, _flank_dy)
# Expanding flank outward by DOVETAIL_CLEARANCE_MM increases half-width along Y by clearance * hyp / dx
_dy_expand = DOVETAIL_CLEARANCE_MM * (_hyp / _flank_dx)
FEMALE_DEPTH = DOVETAIL_DEPTH_MM + DOVETAIL_TIP_CLEAR_MM  # 4.85 mm
# At x = 0 (outer wall), neck half-width expands by _dy_expand
FEMALE_NECK_HALF = (DOVETAIL_NECK_W_MM / 2.0) + _dy_expand
# At x = FEMALE_DEPTH, head half-width follows exact same flank slope from FEMALE_NECK_HALF
_flank_slope = _flank_dy / _flank_dx
FEMALE_HEAD_HALF = FEMALE_NECK_HALF + FEMALE_DEPTH * _flank_slope


def _build_single_module() -> Part:
    with BuildPart() as rack_bp:
        # ======================================================================
        # 1. Core 3-Tier Stepped Solid Body (Profile in YZ, extruded along X)
        # ======================================================================
        with BuildSketch(Plane.YZ):
            with BuildLine():
                Polyline(
                    (0.0, 0.0),
                    (Y3, 0.0),
                    (Y3, Z3 + LIP_MAX_H_MM),
                    (Y3 - LIP_THICKNESS_MM, Z3 + LIP_MAX_H_MM),
                    (Y3 - LIP_THICKNESS_MM, Z3),
                    (Y2 + LIP_THICKNESS_MM, Z3),
                    (Y2 + LIP_THICKNESS_MM, Z3 + LIP_MAX_H_MM),
                    (Y2, Z3 + LIP_MAX_H_MM),
                    (Y2, Z2),
                    (Y1 + LIP_THICKNESS_MM, Z2),
                    (Y1 + LIP_THICKNESS_MM, Z2 + LIP_MAX_H_MM),
                    (Y1, Z2 + LIP_MAX_H_MM),
                    (Y1, Z1),
                    (LIP_THICKNESS_MM, Z1),
                    (LIP_THICKNESS_MM, Z1 + LIP_MAX_H_MM),
                    (0.0, Z1 + LIP_MAX_H_MM),
                    close=True,
                )
            make_face()
        extrude(amount=HALF_W, both=True)

        # ======================================================================
        # 2. Carve 3 Self-Supporting 45-Deg Vaulted Arch Tunnels Under Tiers 2 & 3
        # ======================================================================
        # Bay centers along X: (-46.0, 0.0, +46.0)
        bay_step_x = ARCH_BAY_W + INNER_PIER_T_MM  # 46.0 mm
        bay_centers_x = tuple((i - (ARCH_BAY_COUNT - 1) / 2.0) * bay_step_x for i in range(ARCH_BAY_COUNT))
        half_bay = ARCH_BAY_W / 2.0  # 20.0 mm
        crown_flat = 1.5             # Small 3.0 mm flat top crown (effortless 3 mm bridge, zero knife peak)

        # Tier 2 vaulted cutouts (Y = Y1 + 4.0 .. Y2, leaves 4 mm front riser wall)
        t2_crown_z = Z2 - DECK_THICKNESS_MM - 2.0        # 28.0 mm (6 mm solid deck above crown)
        t2_spring_z = t2_crown_z - (half_bay - crown_flat)  # 9.5 mm vertical pier legs
        with BuildPart(mode=Mode.PRIVATE) as arch_t2_cutter:
            for bx in bay_centers_x:
                with BuildSketch(Plane.XZ.offset(-(Y1 + 4.0))):
                    with BuildLine():
                        Polyline(
                            (bx - half_bay, -1.0),
                            (bx - half_bay, t2_spring_z),
                            (bx - crown_flat, t2_crown_z),
                            (bx + crown_flat, t2_crown_z),
                            (bx + half_bay, t2_spring_z),
                            (bx + half_bay, -1.0),
                            close=True,
                        )
                    make_face()
            # Plane.XZ normal is -Y, so extruding negative moves along +Y from Y1+4 to Y3-REAR_WALL_T
            extrude(amount=-(Y3 - REAR_WALL_T_MM - (Y1 + 4.0)))
        add(arch_t2_cutter.part, mode=Mode.SUBTRACT)

        # Tier 3 taller vaulted cutouts (Y = Y2 + 4.0 .. Y3 - REAR_WALL_T)
        t3_crown_z = Z3 - DECK_THICKNESS_MM - 2.0        # 56.0 mm (6 mm solid deck above crown)
        t3_spring_z = t3_crown_z - (half_bay - crown_flat)  # 37.5 mm vertical pier legs
        with BuildPart(mode=Mode.PRIVATE) as arch_t3_cutter:
            for bx in bay_centers_x:
                with BuildSketch(Plane.XZ.offset(-(Y2 + 4.0))):
                    with BuildLine():
                        Polyline(
                            (bx - half_bay, -1.0),
                            (bx - half_bay, t3_spring_z),
                            (bx - crown_flat, t3_crown_z),
                            (bx + crown_flat, t3_crown_z),
                            (bx + half_bay, t3_spring_z),
                            (bx + half_bay, -1.0),
                            close=True,
                        )
                    make_face()
            extrude(amount=-(Y3 - REAR_WALL_T_MM - (Y2 + 4.0)))
        add(arch_t3_cutter.part, mode=Mode.SUBTRACT)

        # Open rear ventilation arches cleanly through the rear wall (Z = 6 .. 44 mm)
        rear_arch_crown_z = 44.0
        rear_arch_spring_z = rear_arch_crown_z - (half_bay - crown_flat)  # 25.5 mm
        with BuildPart(mode=Mode.PRIVATE) as rear_window_cutter:
            for bx in bay_centers_x:
                with BuildSketch(Plane.XZ.offset(-(Y3 - REAR_WALL_T_MM - 2.0))):
                    with BuildLine():
                        Polyline(
                            (bx - half_bay, 6.0),
                            (bx - half_bay, rear_arch_spring_z),
                            (bx - crown_flat, rear_arch_crown_z),
                            (bx + crown_flat, rear_arch_crown_z),
                            (bx + half_bay, rear_arch_spring_z),
                            (bx + half_bay, 6.0),
                            close=True,
                        )
                    make_face()
            extrude(amount=-(REAR_WALL_T_MM + 6.0))
        add(rear_window_cutter.part, mode=Mode.SUBTRACT)

        # ======================================================================
        # 3. Scalloped Gentle Front Retaining Lip Dips (Full Label Visibility)
        # ======================================================================
        dip_depth = LIP_MAX_H_MM - LIP_MIN_H_MM  # 2.5 mm
        dip_half_w = 16.0                        # Smooth 32 mm wide gentle scallop per bay
        for tier_y, tier_z in ((0.0, Z1), (Y1, Z2), (Y2, Z3)):
            lip_top_z = tier_z + LIP_MAX_H_MM
            with BuildPart(mode=Mode.PRIVATE) as lip_dip_cutter:
                for bx in bay_centers_x:
                    with BuildSketch(Plane.XZ.offset(-(tier_y - 1.0))):
                        with BuildLine():
                            ThreePointArc(
                                (bx - dip_half_w, lip_top_z + 0.5),
                                (bx, tier_z + LIP_MIN_H_MM),
                                (bx + dip_half_w, lip_top_z + 0.5),
                            )
                            Line((bx + dip_half_w, lip_top_z + 0.5), (bx - dip_half_w, lip_top_z + 0.5))
                        make_face()
                extrude(amount=-(LIP_THICKNESS_MM + 2.0))
            add(lip_dip_cutter.part, mode=Mode.SUBTRACT)

        # ======================================================================
        # 4. Subtle Anti-Slip Deck Grooves on All 3 Tiers (0.6 mm deep)
        # ======================================================================
        groove_len_x = MODULE_WIDTH_X_MM - 16.0  # 134 mm wide groove centered along X
        tier_y_starts = (0.0, Y1, Y2)
        for idx, (y_start, tier_d, tier_z) in enumerate(zip(tier_y_starts, TIER_DEPTHS_Y_MM, TIER_DECK_Z_MM)):
            y_mid = y_start + tier_d / 2.0
            for dy in (-11.0, 11.0):
                with BuildPart(mode=Mode.PRIVATE) as grv:
                    with BuildSketch(Plane.XY.offset(tier_z - GROOVE_DEPTH_MM)):
                        with Locations((0.0, y_mid + dy)):
                            SlotOverall(groove_len_x, GROOVE_WIDTH_MM)
                    extrude(amount=GROOVE_DEPTH_MM + 0.5)
                add(grv.part, mode=Mode.SUBTRACT)

        # ======================================================================
        # 5. Dual Vertical Interlocking Dovetails (+X Male, -X Female)
        # ======================================================================
        # 5a. Male dovetails protruding from right face (X = +HALF_W .. +HALF_W + DOVETAIL_DEPTH)
        for y_c, h_z in DOVETAIL_STATIONS:
            with BuildPart(mode=Mode.PRIVATE) as male_dt:
                with BuildSketch(Plane.XY):
                    with BuildLine():
                        Polyline(
                            (HALF_W - 1.0, y_c - DOVETAIL_NECK_W_MM / 2.0),
                            (HALF_W, y_c - DOVETAIL_NECK_W_MM / 2.0),
                            (HALF_W + DOVETAIL_DEPTH_MM, y_c - DOVETAIL_HEAD_W_MM / 2.0),
                            (HALF_W + DOVETAIL_DEPTH_MM, y_c + DOVETAIL_HEAD_W_MM / 2.0),
                            (HALF_W, y_c + DOVETAIL_NECK_W_MM / 2.0),
                            (HALF_W - 1.0, y_c + DOVETAIL_NECK_W_MM / 2.0),
                            close=True,
                        )
                    make_face()
                # Stop 0.5 mm below shelf deck so top decks stay cleanly flush
                extrude(amount=h_z - 0.5)
            add(male_dt.part)

        # 5b. Matching female dovetail slots cut cleanly into left face (X = -HALF_W .. -HALF_W + FEMALE_DEPTH)
        for y_c, h_z in DOVETAIL_STATIONS:
            with BuildPart(mode=Mode.PRIVATE) as female_dt:
                with BuildSketch(Plane.XY.offset(-1.0)):
                    with BuildLine():
                        Polyline(
                            (-HALF_W - 1.0, y_c - FEMALE_NECK_HALF),
                            (-HALF_W, y_c - FEMALE_NECK_HALF),
                            (-HALF_W + FEMALE_DEPTH, y_c - FEMALE_HEAD_HALF),
                            (-HALF_W + FEMALE_DEPTH, y_c + FEMALE_HEAD_HALF),
                            (-HALF_W, y_c + FEMALE_NECK_HALF),
                            (-HALF_W - 1.0, y_c + FEMALE_NECK_HALF),
                            close=True,
                        )
                    make_face()
                # Cut full height through Z = 0..h_z so modules slide smoothly together from above!
                extrude(amount=h_z + 1.5)
            add(female_dt.part, mode=Mode.SUBTRACT)

    p = rack_bp.part
    p.label = "Modular_SpiceRack_Module"
    return p


def _build_endcap_body(thickness_x: float, outer_side: str) -> Part:
    """Build stepped flush end-cap body (Y=0..164, Z=0..68) with 45-deg outer bevel."""
    # Exact outer stepped silhouette matching module side walls (including front/rear rails)
    c = END_CAP_OUTER_CHAMFER_MM
    outer_pts = [
        (0.0, 0.0),
        (Y3, 0.0),
        (Y3, Z3 + LIP_MAX_H_MM),
        (Y2, Z3 + LIP_MAX_H_MM),
        (Y2, Z2 + LIP_MAX_H_MM),
        (Y1, Z2 + LIP_MAX_H_MM),
        (Y1, Z1 + LIP_MAX_H_MM),
        (0.0, Z1 + LIP_MAX_H_MM),
    ]
    # Inset profile for 45-deg outer finished chamfer (keeps bottom Z=0 flat on bed)
    inset_pts = [
        (c, 0.0),
        (Y3 - c, 0.0),
        (Y3 - c, Z3 + LIP_MAX_H_MM - c),
        (Y2 + c, Z3 + LIP_MAX_H_MM - c),
        (Y2 + c, Z2 + LIP_MAX_H_MM - c),
        (Y1 + c, Z2 + LIP_MAX_H_MM - c),
        (Y1 + c, Z1 + LIP_MAX_H_MM - c),
        (c, Z1 + LIP_MAX_H_MM - c),
    ]

    with BuildPart() as cap_bp:
        # Main straight slab from X=0 outward by (thickness_x - c), then loft 45-deg outer bevel
        slab_t = thickness_x - c
        if outer_side == "left":
            # Mating face at X = 0, outer face at X = -thickness_x
            with BuildSketch(Plane.YZ):
                with BuildLine():
                    Polyline(*outer_pts, close=True)
                make_face()
            extrude(amount=-slab_t)

            with BuildSketch(Plane.YZ.offset(-slab_t)):
                with BuildLine():
                    Polyline(*outer_pts, close=True)
                make_face()
            with BuildSketch(Plane.YZ.offset(-thickness_x)):
                with BuildLine():
                    Polyline(*inset_pts, close=True)
                make_face()
            loft()
        else:
            # Mating face at X = 0, outer face at X = +thickness_x
            with BuildSketch(Plane.YZ):
                with BuildLine():
                    Polyline(*outer_pts, close=True)
                make_face()
            extrude(amount=slab_t)

            with BuildSketch(Plane.YZ.offset(slab_t)):
                with BuildLine():
                    Polyline(*outer_pts, close=True)
                make_face()
            with BuildSketch(Plane.YZ.offset(thickness_x)):
                with BuildLine():
                    Polyline(*inset_pts, close=True)
                make_face()
            loft()
    return cap_bp.part


def _build_left_endcap() -> Part:
    """Left flush end cap (mating face at X=0, male dovetails protruding into +X)."""
    body = _build_endcap_body(END_CAP_THICKNESS_MM, outer_side="left")
    with BuildPart() as left_bp:
        add(body)
        for y_c, h_z in DOVETAIL_STATIONS:
            with BuildPart(mode=Mode.PRIVATE) as male_dt:
                with BuildSketch(Plane.XY):
                    with BuildLine():
                        Polyline(
                            (-1.0, y_c - DOVETAIL_NECK_W_MM / 2.0),
                            (0.0, y_c - DOVETAIL_NECK_W_MM / 2.0),
                            (DOVETAIL_DEPTH_MM, y_c - DOVETAIL_HEAD_W_MM / 2.0),
                            (DOVETAIL_DEPTH_MM, y_c + DOVETAIL_HEAD_W_MM / 2.0),
                            (0.0, y_c + DOVETAIL_NECK_W_MM / 2.0),
                            (-1.0, y_c + DOVETAIL_NECK_W_MM / 2.0),
                            close=True,
                        )
                    make_face()
                extrude(amount=h_z - 0.5)
            add(male_dt.part)
    p = left_bp.part
    p.label = "SpiceRack_EndCap_Left"
    return p


def _build_right_endcap() -> Part:
    """Right flush end cap (mating face at X=0, hidden 45-deg-roofed female slots into +X)."""
    body = _build_endcap_body(END_CAP_THICKNESS_MM, outer_side="right")
    with BuildPart() as right_bp:
        add(body)
        for y_c, h_z in DOVETAIL_STATIONS:
            # Straight female dovetail pocket from Z=0 to h_z, then 45-deg self-supporting roof
            # tapering to X=0 at Z = h_z + FEMALE_DEPTH (stays below step top lip h_z + 6.0 mm!)
            roof_z = h_z + FEMALE_DEPTH
            assert roof_z < h_z + LIP_MAX_H_MM - 0.8, "Female slot 45-deg roof must stay below cap rim"
            with BuildPart(mode=Mode.PRIVATE) as female_dt:
                # Base prism up to h_z
                with BuildSketch(Plane.XY.offset(-1.0)):
                    with BuildLine():
                        Polyline(
                            (-1.0, y_c - FEMALE_NECK_HALF),
                            (0.0, y_c - FEMALE_NECK_HALF),
                            (FEMALE_DEPTH, y_c - FEMALE_HEAD_HALF),
                            (FEMALE_DEPTH, y_c + FEMALE_HEAD_HALF),
                            (0.0, y_c + FEMALE_NECK_HALF),
                            (-1.0, y_c + FEMALE_NECK_HALF),
                            close=True,
                        )
                    make_face()
                extrude(amount=h_z + 1.0)

                # 45-deg self-supporting lofted roof tapering from X=FEMALE_DEPTH back to X=0.05
                with BuildSketch(Plane.XY.offset(h_z)):
                    with BuildLine():
                        Polyline(
                            (-1.0, y_c - FEMALE_NECK_HALF),
                            (0.0, y_c - FEMALE_NECK_HALF),
                            (FEMALE_DEPTH, y_c - FEMALE_HEAD_HALF),
                            (FEMALE_DEPTH, y_c + FEMALE_HEAD_HALF),
                            (0.0, y_c + FEMALE_NECK_HALF),
                            (-1.0, y_c + FEMALE_NECK_HALF),
                            close=True,
                        )
                    make_face()
                with BuildSketch(Plane.XY.offset(roof_z)):
                    with BuildLine():
                        Polyline(
                            (-1.0, y_c - FEMALE_NECK_HALF),
                            (0.05, y_c - FEMALE_NECK_HALF),
                            (0.05, y_c + FEMALE_NECK_HALF),
                            (-1.0, y_c + FEMALE_NECK_HALF),
                            close=True,
                        )
                    make_face()
                loft()
            add(female_dt.part, mode=Mode.SUBTRACT)
    p = right_bp.part
    p.label = "SpiceRack_EndCap_Right"
    return p


part = _build_single_module()
endcap_left = _build_left_endcap()
endcap_right = _build_right_endcap()

# ==============================================================================
# Geometry, Bed-Fit & Full 4-Part Interlock Assertions
# ==============================================================================
bb = part.bounding_box()
assert part.is_valid, "Spice rack module B-Rep must be valid"
assert endcap_left.is_valid, "Left end cap B-Rep must be valid"
assert endcap_right.is_valid, "Right end cap B-Rep must be valid"
assert len(part.solids()) == 1, f"Expected 1 solid, got {len(part.solids())}"
assert len(endcap_left.solids()) == 1, "Left end cap must be 1 solid"
assert len(endcap_right.solids()) == 1, "Right end cap must be 1 solid"
assert abs(bb.size.X - (MODULE_WIDTH_X_MM + DOVETAIL_DEPTH_MM)) < 0.1, f"Unexpected X: {bb.size.X}"
assert abs(bb.size.Y - TOTAL_DEPTH_Y_MM) < 0.1, f"Unexpected Y: {bb.size.Y}"
assert bb.size.X <= 165.0 and bb.size.Y <= 165.0, "Module must fit <= 165 x 165 mm for 180 mm printers!"
assert abs(bb.min.Z) < 1e-4, f"Module must rest flat on Z=0, got min.Z={bb.min.Z}"

# Assemble all 4 parts: Left End Cap (-150) + Module Left (-75) + Module Right (+75) + Right End Cap (+150)
mod_a_vis = part.located(Pos(-MODULE_WIDTH_X_MM / 2.0, 0.0, 0.0))
mod_a_vis.label = "SpiceRack_Module_Left"
mod_a_vis.color = Color(0.86, 0.89, 0.92)

mod_b_vis = part.located(Pos(MODULE_WIDTH_X_MM / 2.0, 0.0, 0.0))
mod_b_vis.label = "SpiceRack_Module_Right"
mod_b_vis.color = Color(0.76, 0.84, 0.90)

cap_l_vis = endcap_left.located(Pos(-MODULE_WIDTH_X_MM, 0.0, 0.0))
cap_l_vis.label = "SpiceRack_EndCap_Left"
cap_l_vis.color = Color(0.32, 0.44, 0.56)

cap_r_vis = endcap_right.located(Pos(MODULE_WIDTH_X_MM, 0.0, 0.0))
cap_r_vis.label = "SpiceRack_EndCap_Right"
cap_r_vis.color = Color(0.32, 0.44, 0.56)

# Verify pairwise zero-collision across all 3 interlocking joints!
for name_pair, p1, p2 in (
    ("LeftCap-LeftMod", cap_l_vis, mod_a_vis),
    ("LeftMod-RightMod", mod_a_vis, mod_b_vis),
    ("RightMod-RightCap", mod_b_vis, cap_r_vis),
):
    ov = p1 & p2
    ov_vol = sum(s.volume for s in ov.solids()) if ov else 0.0
    assert ov_vol < 1e-4, f"{name_pair} collides! Overlap volume = {ov_vol:.4f} mm^3"

# Export standalone printable end caps (STEP + STL) and complete 4-part assembly (STEP)
out_dir = Path(__file__).resolve().parent
export_step(endcap_left, str(out_dir / "spice_rack_endcap_left.step"))
export_stl(endcap_left, str(out_dir / "spice_rack_endcap_left.stl"), tolerance=0.05)
export_step(endcap_right, str(out_dir / "spice_rack_endcap_right.step"))
export_stl(endcap_right, str(out_dir / "spice_rack_endcap_right.stl"), tolerance=0.05)

asm_4part = Compound(
    label="Modular_SpiceRack_Complete_4Part",
    children=[cap_l_vis, mod_a_vis, mod_b_vis, cap_r_vis],
)
export_step(asm_4part, str(out_dir / "spice_rack_2x_assembly.step"))

result = part
