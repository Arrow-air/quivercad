"""
Bottom plate for the drone frame.
"""
from build123d import *
from config import *

# ==========================================
# BOTTOM PLATE SPECIFIC DIMENSIONS
# ==========================================

# Arm cutout geometry (symmetric left/right)
# These are curved openings on the sides of the plate
arm_cutout_inner_x = 60.0     # inner edge x
arm_cutout_outer_x = 120.0    # outer edge x
arm_cutout_y_span = 67.57     # half-height of the straight section
arm_cutout_corner_offset = 7.07  # diagonal offset at corners

# Cockpit openings (front and back)
cockpit_inner_y = 60.0        # where cockpit opening starts
cockpit_outer_y = 135.0       # where cockpit meets plate edge
cockpit_inner_half_width = 27.57
cockpit_outer_half_width = 80.0
cockpit_corner_y = 125.0      # y where the 10mm corner radius starts

# Center slot dimensions (rounded rectangle)
center_slot_half_width = 8.0
center_slot_half_height = 12.0
center_slot_corner_radius = 1.5

# Battery wall rivet holes (4.2mm) - same as mid plate
battery_wall_rivet_positions = [
    (-135.0, -80.0), (-135.0, -40.0), (-135.0, 0.0), (-135.0, 40.0), (-135.0, 80.0),
    (135.0, -80.0), (135.0, -40.0), (135.0, 0.0), (135.0, 40.0), (135.0, 80.0),
]

# FC/ESC mounting holes (4.2mm diameter) - 3x3 grid pattern
fc_mount_positions = [
    (-39.0, 39.0), (0.0, 39.0), (39.0, 39.0),
    (-39.0, 0.0),  (0.0, 0.0),  (39.0, 0.0),
    (-39.0, -39.0), (0.0, -39.0), (39.0, -39.0),
]

# Small inner holes (3mm diameter)
small_inner_positions = [
    (-19.0, 19.0), (19.0, 19.0),
    (-19.0, -19.0), (19.0, -19.0),
]

# Edge electronics holes (3.2mm diameter)
edge_electronics_positions = [
    (-20.0, 142.5), (0.0, 142.5), (20.0, 142.5),
    (-20.0, -142.5), (0.0, -142.5), (20.0, -142.5),
    (-60.0, -142.5),  # asymmetric - only on bottom left
]

# Corner mounting holes (4.3mm diameter) - for standoffs
corner_mount_positions = [
    # Front left quad
    (-100.0, 110.5), (-100.0, 135.5),
    (-135.0, 110.5), (-135.0, 135.5),
    # Front right quad
    (100.0, 110.5), (100.0, 135.5),
    (135.0, 110.5), (135.0, 135.5),
    # Back left quad
    (-100.0, -110.5), (-100.0, -135.5),
    (-135.0, -110.5), (-135.0, -135.5),
    # Back right quad
    (100.0, -110.5), (100.0, -135.5),
    (135.0, -110.5), (135.0, -135.5),
]


def make_bottom_plate() -> Part:
    """Create the bottom plate geometry."""

    with BuildPart() as part:

        # --- A. The Silhouette (Outline with cutouts) ---
        with BuildSketch() as profile:
            # Start with basic chamfered rectangle
            Rectangle(frame_width, frame_height)
            chamfer(vertices(), length=chamfer_size)
            fillet(vertices(), radius=corner_radius)

        extrude(amount=plate_thickness)

        # --- B. Arm Cutouts (left and right) ---
        with BuildSketch() as left_arm:
            # Left arm cutout - curved opening
            with BuildLine():
                l1 = Line((-arm_cutout_inner_x, arm_cutout_y_span),
                          (-arm_cutout_inner_x, -arm_cutout_y_span))
                arc1 = TangentArc(l1 @ 1, (-arm_cutout_inner_x - arm_cutout_corner_offset,
                                           -arm_cutout_y_span - arm_cutout_corner_offset), tangent=(l1 % 1))
                l2 = Line(arc1 @ 1, (-arm_cutout_outer_x + arm_cutout_corner_offset,
                                     -cockpit_inner_y - arm_cutout_corner_offset - 7))
                arc2 = TangentArc(l2 @ 1, (-arm_cutout_outer_x, -arm_cutout_y_span), tangent=(l2 % 1))
                l3 = Line(arc2 @ 1, (-arm_cutout_outer_x, arm_cutout_y_span))
                arc3 = TangentArc(l3 @ 1, (-arm_cutout_outer_x + arm_cutout_corner_offset,
                                           arm_cutout_y_span + arm_cutout_corner_offset + 7), tangent=(l3 % 1))
                l4 = Line(arc3 @ 1, (-arm_cutout_inner_x - arm_cutout_corner_offset,
                                     arm_cutout_y_span + arm_cutout_corner_offset))
                arc4 = TangentArc(l4 @ 1, (-arm_cutout_inner_x, arm_cutout_y_span), tangent=(l4 % 1))
            make_face()
        extrude(amount=plate_thickness, mode=Mode.SUBTRACT)

        with BuildSketch() as right_arm:
            # Right arm cutout - mirror of left
            with BuildLine():
                l1 = Line((arm_cutout_inner_x, -arm_cutout_y_span),
                          (arm_cutout_inner_x, arm_cutout_y_span))
                arc1 = TangentArc(l1 @ 1, (arm_cutout_inner_x + arm_cutout_corner_offset,
                                           arm_cutout_y_span + arm_cutout_corner_offset), tangent=(l1 % 1))
                l2 = Line(arc1 @ 1, (arm_cutout_outer_x - arm_cutout_corner_offset,
                                     cockpit_inner_y + arm_cutout_corner_offset + 7))
                arc2 = TangentArc(l2 @ 1, (arm_cutout_outer_x, arm_cutout_y_span), tangent=(l2 % 1))
                l3 = Line(arc2 @ 1, (arm_cutout_outer_x, -arm_cutout_y_span))
                arc3 = TangentArc(l3 @ 1, (arm_cutout_outer_x - arm_cutout_corner_offset,
                                           -arm_cutout_y_span - arm_cutout_corner_offset - 7), tangent=(l3 % 1))
                l4 = Line(arc3 @ 1, (arm_cutout_inner_x + arm_cutout_corner_offset,
                                     -arm_cutout_y_span - arm_cutout_corner_offset))
                arc4 = TangentArc(l4 @ 1, (arm_cutout_inner_x, -arm_cutout_y_span), tangent=(l4 % 1))
            make_face()
        extrude(amount=plate_thickness, mode=Mode.SUBTRACT)

        # --- C. Front Cockpit Opening ---
        with BuildSketch() as front_cockpit:
            with BuildLine():
                # Start at inner right, go counter-clockwise
                l1 = Line((cockpit_inner_half_width, cockpit_inner_y),
                          (-cockpit_inner_half_width, cockpit_inner_y))
                arc1 = TangentArc(l1 @ 1, (-cockpit_inner_half_width - arm_cutout_corner_offset,
                                           cockpit_inner_y + arm_cutout_corner_offset), tangent=(l1 % 1))
                l2 = Line(arc1 @ 1, (-cockpit_outer_half_width + arm_cutout_corner_offset + 3,
                                     cockpit_outer_y - arm_cutout_corner_offset - 3))
                arc2 = TangentArc(l2 @ 1, (-90.0, cockpit_corner_y - 2.57), tangent=(l2 % 1))
                l3 = Line(arc2 @ 1, (-90.0, cockpit_corner_y))
                arc3 = TangentArc(l3 @ 1, (-cockpit_outer_half_width, cockpit_outer_y), tangent=(l3 % 1))
                l4 = Line(arc3 @ 1, (cockpit_outer_half_width, cockpit_outer_y))
                arc4 = TangentArc(l4 @ 1, (90.0, cockpit_corner_y), tangent=(l4 % 1))
                l5 = Line(arc4 @ 1, (90.0, cockpit_corner_y - 2.57))
                arc5 = TangentArc(l5 @ 1, (cockpit_outer_half_width - arm_cutout_corner_offset - 3,
                                           cockpit_outer_y - arm_cutout_corner_offset - 3), tangent=(l5 % 1))
                l6 = Line(arc5 @ 1, (cockpit_inner_half_width + arm_cutout_corner_offset,
                                     cockpit_inner_y + arm_cutout_corner_offset))
                arc6 = TangentArc(l6 @ 1, (cockpit_inner_half_width, cockpit_inner_y), tangent=(l6 % 1))
            make_face()
        extrude(amount=plate_thickness, mode=Mode.SUBTRACT)

        # --- D. Back Cockpit Opening (mirror of front) ---
        with BuildSketch() as back_cockpit:
            with BuildLine():
                l1 = Line((-cockpit_inner_half_width, -cockpit_inner_y),
                          (cockpit_inner_half_width, -cockpit_inner_y))
                arc1 = TangentArc(l1 @ 1, (cockpit_inner_half_width + arm_cutout_corner_offset,
                                           -cockpit_inner_y - arm_cutout_corner_offset), tangent=(l1 % 1))
                l2 = Line(arc1 @ 1, (cockpit_outer_half_width - arm_cutout_corner_offset - 3,
                                     -cockpit_outer_y + arm_cutout_corner_offset + 3))
                arc2 = TangentArc(l2 @ 1, (90.0, -cockpit_corner_y + 2.57), tangent=(l2 % 1))
                l3 = Line(arc2 @ 1, (90.0, -cockpit_corner_y))
                arc3 = TangentArc(l3 @ 1, (cockpit_outer_half_width, -cockpit_outer_y), tangent=(l3 % 1))
                l4 = Line(arc3 @ 1, (-cockpit_outer_half_width, -cockpit_outer_y))
                arc4 = TangentArc(l4 @ 1, (-90.0, -cockpit_corner_y), tangent=(l4 % 1))
                l5 = Line(arc4 @ 1, (-90.0, -cockpit_corner_y + 2.57))
                arc5 = TangentArc(l5 @ 1, (-cockpit_outer_half_width + arm_cutout_corner_offset + 3,
                                           -cockpit_outer_y + arm_cutout_corner_offset + 3), tangent=(l5 % 1))
                l6 = Line(arc5 @ 1, (-cockpit_inner_half_width - arm_cutout_corner_offset,
                                     -cockpit_inner_y - arm_cutout_corner_offset))
                arc6 = TangentArc(l6 @ 1, (-cockpit_inner_half_width, -cockpit_inner_y), tangent=(l6 % 1))
            make_face()
        extrude(amount=plate_thickness, mode=Mode.SUBTRACT)

        # --- E. Center Slot ---
        with BuildSketch() as center_slot:
            RectangleRounded(
                center_slot_half_width * 2,
                center_slot_half_height * 2,
                center_slot_corner_radius
            )
        extrude(amount=plate_thickness, mode=Mode.SUBTRACT)

        # --- F. All Mounting Holes ---
        with BuildSketch() as holes:
            # Outer edge slots (same as other plates)
            for x, y in outer_slot_positions:
                with Locations((x, y)):
                    SlotOverall(outer_slot_height, outer_slot_width, rotation=90)

            # Battery wall rivets (4.2mm)
            for x, y in battery_wall_rivet_positions:
                with Locations((x, y)):
                    Circle(radius=4.2 / 2)

            # FC/ESC mounting holes (4.2mm)
            for x, y in fc_mount_positions:
                with Locations((x, y)):
                    Circle(radius=4.2 / 2)

            # Small inner holes (3mm)
            for x, y in small_inner_positions:
                with Locations((x, y)):
                    Circle(radius=3.0 / 2)

            # Edge electronics holes (3.2mm)
            for x, y in edge_electronics_positions:
                with Locations((x, y)):
                    Circle(radius=3.2 / 2)

            # Corner mounting holes (4.3mm)
            for x, y in corner_mount_positions:
                with Locations((x, y)):
                    Circle(radius=4.3 / 2)

        extrude(amount=plate_thickness, mode=Mode.SUBTRACT)

    return part.part


# Allow running this file directly for testing
if __name__ == "__main__":
    from ocp_vscode import show
    bottom_plate = make_bottom_plate()
    show(bottom_plate, names=["Bottom Plate"])
