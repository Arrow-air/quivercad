"""
Battery walls for the drone frame.
These are 30x100mm aluminum tubes that run along the sides of the frame,
between the mid and bottom plates.
"""
from build123d import *

# ==========================================
# TUBE DIMENSIONS
# ==========================================
wall_width = 30.0    # X dimension (tube width)
wall_height = 100.0  # Z dimension (tube height)
wall_length = 300.0  # Y dimension (runs full frame length)
wall_thickness = 2.0  # tube wall thickness
wall_x_offset = 135.0  # distance from center to wall centerline

# ==========================================
# TOP FACE FEATURES (Z = +wall_height/2)
# ==========================================
rivet_y_positions = [-80.0, -40.0, 0.0, 40.0, 80.0]  # shared with bottom
rivet_hole_dia = 4.2

motor_arm_screw_dia = 3.0
motor_arm_screw_positions = [
    (-1.72, -109.24),   # (X, Y) in wall-local coords
    (9.60, -120.55),
    (-1.72, 109.24),
    (9.60, 120.55),
]

wiring_slot_y_positions = [-20.0, 20.0]  # shared with bottom

# End cuts (angled transition from outer to inner edge)
top_inner_cut = 14.34  # inner portion cut back from each end
top_outer_cut = 22.07  # outer portion cut back from each end

# ==========================================
# BOTTOM FACE FEATURES (Z = -wall_height/2)
# ==========================================
# Landing gear adapter screw clearance holes
landing_gear_screw_positions = [-135.5, -110.5, 110.5, 135.5]
landing_gear_screw_dia = 6

# 45° chamfered corners on outer edge
bottom_chamfer_size = 22.0

# ==========================================
# INNER FACE FEATURES (X = +wall_width/2)
# ==========================================
# Battery slider mounting holes along centerline
slider_mount_y_positions = [-112.5, -67.5, -22.5, 0.0, 22.5, 67.5, 112.5]
slider_mount_hole_dia = 4.2

# Equipment mounting holes at ends
equip_mount_z_positions = [-22.47, -11.24, 11.24, 22.47]
equip_mount_y = 142.5
equip_mount_hole_dia = 4.2

# Large access holes (9mm dia)
inner_large_hole_dia = 9.0
inner_large_hole_positions = [
    (19.0, 19.0),   # (Y, Z)
    (19.0, -19.0),
    (-19.0, 19.0),
    (-19.0, -19.0),
]
hole_clearance_radius = inner_large_hole_dia / 2 + 4.5  # clearance around triangles

# Weight reduction triangles - two rows of 13 interlaced triangles
triangle_base_width = 40.0
triangle_height = 22.0
triangle_corner_fillet = 3.0

# Triangle row Z boundaries (25mm gap in middle for mounting holes)
upper_row_top_z = 38.0
upper_row_bottom_z = 12.5
lower_row_top_z = -12.5
lower_row_bottom_z = -38.0

# Triangle Y positions (7 in group A, 6 in group B, interlaced)
triangle_y_positions_a = [-135.0, -90.0, -45.0, 0.0, 45.0, 90.0, 135.0]
triangle_y_positions_b = [-112.5, -67.5, -22.5, 22.5, 67.5, 112.5]

# Corner notches (L-shaped transitions at top corners)
corner_notch_inner_y = 135.65
corner_notch_mid_y = 148.0
corner_notch_outer_y = 150.0
corner_notch_corner_radius = 2.0
corner_notch_top_z = 48.0
corner_notch_bottom_z = 30.5

# ==========================================
# OUTER FACE FEATURES (X = -wall_width/2)
# ==========================================
# Large weight reduction holes
outer_weight_hole_dia = 65.0
outer_weight_hole_y_positions = [-90.0, 90.0]
outer_weight_hole_z = -2.0

# Side attachment bolt holes
side_attach_bolt_dia = 3.0
side_attach_bolt_positions = [
    (19.0, 17.0),    # (Y, Z)
    (19.0, -21.0),
    (-19.0, 17.0),
    (-19.0, -21.0),
]

# Central wiring slot (rounded rectangle)
wiring_slot_width = 13.0
wiring_slot_height = 24.0
wiring_slot_corner_radius = 1.5
wiring_slot_center_z = -2.0

# Enclosure mounting screw holes
enclosure_screw_dia = 3.1
enclosure_screw_y_positions = [-115.35, 115.35]
enclosure_screw_z = 35.0


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def _add_top_face_features():
    """Add all features to the top face (Z = +wall_height/2)."""
    from config import outer_slot_width, outer_slot_height
    half_length = wall_length / 2
    top_plane = Plane.XY.offset(wall_height / 2)

    # Rivet holes
    with BuildSketch(top_plane) as sketch:
        for y_pos in rivet_y_positions:
            with Locations((0, y_pos)):
                Circle(radius=rivet_hole_dia / 2)
    extrude(sketch.sketch, amount=-wall_thickness, mode=Mode.SUBTRACT)

    # Motor arm connector screw holes
    with BuildSketch(top_plane) as sketch:
        for x_pos, y_pos in motor_arm_screw_positions:
            with Locations((x_pos, y_pos)):
                Circle(radius=motor_arm_screw_dia / 2)
    extrude(sketch.sketch, amount=-wall_thickness, mode=Mode.SUBTRACT)

    # Wiring slots
    with BuildSketch(top_plane) as sketch:
        for y_pos in wiring_slot_y_positions:
            with Locations((0, y_pos)):
                SlotOverall(outer_slot_height, outer_slot_width, rotation=90)
    extrude(sketch.sketch, amount=-wall_thickness, mode=Mode.SUBTRACT)

    # End cuts - angled transition from outer to inner edge
    inner_cut_y = half_length - top_inner_cut  # 135.66
    outer_cut_y = half_length - top_outer_cut  # 127.93
    top_outer_x = -wall_width / 2 - 1  # past outer edge
    inner_x = wall_width / 2 + 1  # past inner edge
    transition_x = -7.27  # where angled cut meets inner cut line

    # +Y end cut
    with BuildSketch(top_plane) as sketch:
        with BuildLine():
            Polyline([
                (inner_x, half_length + 1),
                (inner_x, inner_cut_y),
                (transition_x, inner_cut_y),
                (top_outer_x, outer_cut_y),
                (top_outer_x, half_length + 1),
                (inner_x, half_length + 1),
            ])
        make_face()
    extrude(sketch.sketch, amount=-wall_thickness, mode=Mode.SUBTRACT)

    # -Y end cut (mirrored)
    with BuildSketch(top_plane) as sketch:
        with BuildLine():
            Polyline([
                (inner_x, -half_length - 1),
                (inner_x, -inner_cut_y),
                (transition_x, -inner_cut_y),
                (top_outer_x, -outer_cut_y),
                (top_outer_x, -half_length - 1),
                (inner_x, -half_length - 1),
            ])
        make_face()
    extrude(sketch.sketch, amount=-wall_thickness, mode=Mode.SUBTRACT)


def _add_bottom_face_features():
    """Add all features to the bottom face (Z = -wall_height/2)."""
    from config import outer_slot_width, outer_slot_height
    half_length = wall_length / 2
    bottom_plane = Plane.XY.offset(-wall_height / 2)

    # Rivet holes and landing gear adapter screw clearance holes
    with BuildSketch(bottom_plane) as sketch:
        for y_pos in rivet_y_positions:
            with Locations((0, y_pos)):
                Circle(radius=rivet_hole_dia / 2)
        for y_pos in landing_gear_screw_positions:
            with Locations((0, y_pos)):
                Circle(radius=landing_gear_screw_dia / 2)
    extrude(sketch.sketch, amount=wall_thickness, mode=Mode.SUBTRACT)

    # Wiring slots
    with BuildSketch(bottom_plane) as sketch:
        for y_pos in wiring_slot_y_positions:
            with Locations((0, y_pos)):
                SlotOverall(outer_slot_height, outer_slot_width, rotation=90)
    extrude(sketch.sketch, amount=wall_thickness, mode=Mode.SUBTRACT)

    # 45° chamfered corners on outer edge
    outer_x = -wall_width / 2
    chamfer_start_x = 7.0
    chamfer_y = half_length - bottom_chamfer_size

    # +Y end chamfer
    with BuildSketch(bottom_plane) as sketch:
        with BuildLine():
            Polyline([
                (outer_x - 1, chamfer_y),
                (outer_x - 1, half_length + 1),
                (chamfer_start_x, half_length + 1),
                (outer_x - 1, chamfer_y),
            ])
        make_face()
    extrude(sketch.sketch, amount=wall_height, mode=Mode.SUBTRACT)

    # -Y end chamfer
    with BuildSketch(bottom_plane) as sketch:
        with BuildLine():
            Polyline([
                (outer_x - 1, -chamfer_y),
                (outer_x - 1, -half_length - 1),
                (chamfer_start_x, -half_length - 1),
                (outer_x - 1, -chamfer_y),
            ])
        make_face()
    extrude(sketch.sketch, amount=wall_height, mode=Mode.SUBTRACT)


def _add_outer_face_features():
    """Add all features to the outer face (facing away from drone center)."""
    outer_face_plane = Plane.YZ.offset(-wall_width / 2)

    # Large weight reduction holes (65mm diameter)
    with BuildSketch(outer_face_plane) as sketch:
        for y_pos in outer_weight_hole_y_positions:
            with Locations((y_pos, outer_weight_hole_z)):
                Circle(radius=outer_weight_hole_dia / 2)
    extrude(sketch.sketch, amount=wall_thickness, mode=Mode.SUBTRACT)

    # Side attachment bolt holes (3mm diameter)
    with BuildSketch(outer_face_plane) as sketch:
        for y_pos, z_pos in side_attach_bolt_positions:
            with Locations((y_pos, z_pos)):
                Circle(radius=side_attach_bolt_dia / 2)
    extrude(sketch.sketch, amount=wall_thickness, mode=Mode.SUBTRACT)

    # Central wiring slot (rounded rectangle)
    with BuildSketch(outer_face_plane) as sketch:
        with Locations((0, wiring_slot_center_z)):
            RectangleRounded(
                wiring_slot_width,
                wiring_slot_height,
                wiring_slot_corner_radius
            )
    extrude(sketch.sketch, amount=wall_thickness, mode=Mode.SUBTRACT)

    # Enclosure mounting screw holes (3.1mm diameter)
    with BuildSketch(outer_face_plane) as sketch:
        for y_pos in enclosure_screw_y_positions:
            with Locations((y_pos, enclosure_screw_z)):
                Circle(radius=enclosure_screw_dia / 2)
    extrude(sketch.sketch, amount=wall_thickness, mode=Mode.SUBTRACT)


def _add_inner_face_features():
    """Add all features to the inner face (facing drone center)."""
    inner_face_plane = Plane.YZ.offset(wall_width / 2)

    # Battery slider mounting holes along centerline (Z=0)
    with BuildSketch(inner_face_plane) as sketch:
        for y_pos in slider_mount_y_positions:
            with Locations((y_pos, 0)):
                Circle(radius=slider_mount_hole_dia / 2)
    extrude(sketch.sketch, amount=-wall_thickness, mode=Mode.SUBTRACT)

    # Equipment mounting holes at ends (Y=±142.5)
    with BuildSketch(inner_face_plane) as sketch:
        for z_pos in equip_mount_z_positions:
            with Locations((equip_mount_y, z_pos)):
                Circle(radius=equip_mount_hole_dia / 2)
            with Locations((-equip_mount_y, z_pos)):
                Circle(radius=equip_mount_hole_dia / 2)
    extrude(sketch.sketch, amount=-wall_thickness, mode=Mode.SUBTRACT)

    # Large access holes (9mm dia)
    with BuildSketch(inner_face_plane) as sketch:
        for y_pos, z_pos in inner_large_hole_positions:
            with Locations((y_pos, z_pos)):
                Circle(radius=inner_large_hole_dia / 2)
    extrude(sketch.sketch, amount=-wall_thickness, mode=Mode.SUBTRACT)

    # Weight reduction triangular slots - two rows of 13 interlaced triangles
    half_base = triangle_base_width / 2
    upper_hole_positions = [(19.0, 19.0), (-19.0, 19.0)]
    lower_hole_positions = [(19.0, -19.0), (-19.0, -19.0)]

    # Upper row: Group A points UP, Group B points DOWN
    _create_triangle_group(
        inner_face_plane, triangle_y_positions_a,
        base_z=upper_row_bottom_z, peak_z=upper_row_bottom_z + triangle_height,
        half_base=half_base, has_end_triangles=True,
        hole_positions=upper_hole_positions, hole_clearance=hole_clearance_radius,
        fillet_radius=triangle_corner_fillet
    )
    _create_triangle_group(
        inner_face_plane, triangle_y_positions_b,
        base_z=upper_row_top_z, peak_z=upper_row_top_z - triangle_height,
        half_base=half_base, has_end_triangles=False,
        hole_positions=upper_hole_positions, hole_clearance=hole_clearance_radius,
        fillet_radius=triangle_corner_fillet
    )

    # Lower row: Group A points DOWN, Group B points UP
    _create_triangle_group(
        inner_face_plane, triangle_y_positions_a,
        base_z=lower_row_top_z, peak_z=lower_row_top_z - triangle_height,
        half_base=half_base, has_end_triangles=True,
        hole_positions=lower_hole_positions, hole_clearance=hole_clearance_radius,
        fillet_radius=triangle_corner_fillet
    )
    _create_triangle_group(
        inner_face_plane, triangle_y_positions_b,
        base_z=lower_row_bottom_z, peak_z=lower_row_bottom_z + triangle_height,
        half_base=half_base, has_end_triangles=False,
        hole_positions=lower_hole_positions, hole_clearance=hole_clearance_radius,
        fillet_radius=triangle_corner_fillet
    )

    # Corner notches (L-shaped transitions at top corners)
    _create_corner_notch(inner_face_plane, y_sign=+1)  # +Y end
    _create_corner_notch(inner_face_plane, y_sign=-1)  # -Y end


def _create_corner_notch(plane, y_sign: float):
    """
    Create an L-shaped corner notch with rounded corners.

    Args:
        plane: The sketch plane (inner face)
        y_sign: +1 for positive Y end, -1 for negative Y end
    """
    notch_fillet = corner_notch_corner_radius
    inner_y = y_sign * corner_notch_inner_y
    outer_y = y_sign * corner_notch_outer_y

    # The fillet offsets need to account for the direction
    fillet_inner = y_sign * notch_fillet
    fillet_outer = y_sign * notch_fillet

    # Radius signs for the arcs (depend on which side we're on)
    inner_arc_radius = -notch_fillet if y_sign > 0 else notch_fillet
    outer_arc_radius = notch_fillet if y_sign > 0 else -notch_fillet

    with BuildSketch(plane) as sketch:
        with BuildLine():
            Line((inner_y, corner_notch_top_z),
                 (inner_y, corner_notch_bottom_z + notch_fillet))
            RadiusArc((inner_y, corner_notch_bottom_z + notch_fillet),
                      (inner_y + fillet_inner, corner_notch_bottom_z),
                      radius=inner_arc_radius)
            Line((inner_y + fillet_inner, corner_notch_bottom_z),
                 (outer_y - fillet_outer, corner_notch_bottom_z))
            RadiusArc((outer_y - fillet_outer, corner_notch_bottom_z),
                      (outer_y, corner_notch_bottom_z - notch_fillet),
                      radius=outer_arc_radius)
            Line((outer_y, corner_notch_bottom_z - notch_fillet),
                 (outer_y, corner_notch_top_z))
            Line((outer_y, corner_notch_top_z),
                 (inner_y, corner_notch_top_z))
        make_face()
    extrude(sketch.sketch, amount=-wall_thickness, mode=Mode.SUBTRACT)


def _create_triangle_group(
    plane,
    y_positions: list,
    base_z: float,
    peak_z: float,
    half_base: float,
    has_end_triangles: bool,
    hole_positions: list,
    hole_clearance: float,
    fillet_radius: float,
):
    """
    Create a group of triangles on the given plane and extrude to cut.

    Args:
        plane: The sketch plane (inner face)
        y_positions: List of Y positions for triangle peaks
        base_z: Z coordinate of the triangle base
        peak_z: Z coordinate of the triangle peak
        half_base: Half the width of the triangle base
        has_end_triangles: If True, triangles at Y=±135 are right triangles
        hole_positions: List of (y, z) tuples for clearance circles
        hole_clearance: Radius of clearance circles around holes
        fillet_radius: Radius for filleting triangle vertices
    """
    with BuildSketch(plane) as sketch:
        for peak_y in y_positions:
            if has_end_triangles and peak_y == -135.0:
                # Right triangle at -Y end
                with BuildLine():
                    Polyline([
                        (peak_y, base_z),
                        (peak_y + half_base, base_z),
                        (peak_y, peak_z),
                        (peak_y, base_z),
                    ])
                make_face()
            elif has_end_triangles and peak_y == 135.0:
                # Right triangle at +Y end
                with BuildLine():
                    Polyline([
                        (peak_y - half_base, base_z),
                        (peak_y, base_z),
                        (peak_y, peak_z),
                        (peak_y - half_base, base_z),
                    ])
                make_face()
            else:
                # Full triangle
                with BuildLine():
                    Polyline([
                        (peak_y - half_base, base_z),
                        (peak_y + half_base, base_z),
                        (peak_y, peak_z),
                        (peak_y - half_base, base_z),
                    ])
                make_face()

        # Round the triangle vertices
        fillet(sketch.vertices(), radius=fillet_radius)

        # Subtract clearance zones around holes
        for hole_y, hole_z in hole_positions:
            with Locations((hole_y, hole_z)):
                Circle(radius=hole_clearance, mode=Mode.SUBTRACT)

    extrude(sketch.sketch, amount=-wall_thickness, mode=Mode.SUBTRACT)


def make_battery_wall() -> Part:
    """Create a single battery wall (30x100mm tube), centered at origin."""

    inner_width = wall_width - 2 * wall_thickness
    inner_height = wall_height - 2 * wall_thickness
    half_length = wall_length / 2

    with BuildPart() as wall:
        # Create the basic tube
        with BuildSketch(Plane.XZ.offset(-half_length)):
            Rectangle(wall_width, wall_height)
            Rectangle(inner_width, inner_height, mode=Mode.SUBTRACT)
        extrude(amount=wall_length)

        # Top face features (rivet holes, motor arm screws, wiring slots, end cuts)
        _add_top_face_features()

        # Bottom face features (rivet holes, extra holes, wiring slots, corner chamfers)
        _add_bottom_face_features()

        # Inner surface features (slider mounts, access holes, triangles, corner notches)
        _add_inner_face_features()

        # Outer surface features (weight reduction holes, bolt holes, wiring slot, enclosure screws)
        _add_outer_face_features()

    return wall.part


def make_left_wall() -> Part:
    """Create the left battery wall, positioned at X = -135."""
    wall = make_battery_wall()
    return wall.move(Location((-wall_x_offset, 0, 0)))


def make_right_wall() -> Part:
    """Create the right battery wall, positioned at X = +135."""
    wall = make_battery_wall()
    # Mirror for right side (rotate 180° around Z so inner face points toward center)
    return wall.rotate(Axis.Z, 180).move(Location((wall_x_offset, 0, 0)))


# Allow running this file directly for testing
if __name__ == "__main__":
    from ocp_vscode import show

    left = make_left_wall()
    right = make_right_wall()

    show(
        left, right,
        names=["Left Battery Wall", "Right Battery Wall"],
        colors=["steelblue", "steelblue"]
    )
