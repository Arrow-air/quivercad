"""
Top plate for the drone frame.
"""
from build123d import *
from config import *

# ==========================================
# TOP PLATE SPECIFIC DIMENSIONS
# ==========================================

# V-tail cutout
v_base_width = 217.08
v_tip_width = 42.92
v_depth = 88.54

# Center slots (rounded rectangles at x=±72)
center_slot_width = 17.04
center_slot_height = 54.17
center_slot_corner_radius = 5.41
center_slot_positions = [(72.0, -3.41), (-72.0, -3.41)]

# Corner rivet holes (4.2mm) - top plate only
corner_rivet_positions = [
    (-142.0, -65.0), (-142.0, 65.0), (142.0, -65.0), (142.0, 65.0),
]
# Note: cockpit_rivet_positions imported from config.py

# Electronics mounting holes (3.2mm diameter)
electronics_positions = [
    (-120.0, 0.0), (-40.0, 0.0), (40.0, 0.0), (120.0, 0.0),
    (-43.63, -76.37), (43.63, -76.37)
]

# Single mounting hole (4mm diameter)
single_mount_pos = (0.0, 110.0)
single_mount_dia = 4.0


def make_top_plate() -> Part:
    """Create the top plate geometry."""

    with BuildPart() as part:

        # --- A. The Silhouette (Outline + V-Tail) ---
        with BuildSketch() as profile:
            Rectangle(frame_width, frame_height)
            chamfer(vertices(), length=chamfer_size)

            # V-Tail Cut
            # Note: Polygon auto-centers, so we scale both depth and width delta by 2x
            adjusted_base_half = v_tip_width/2 + (v_base_width - v_tip_width)
            with Locations((0, -frame_height/2)):
                Polygon([
                    (-adjusted_base_half, 0),
                    (-v_tip_width/2, v_depth * 2),
                    (v_tip_width/2, v_depth * 2),
                    (adjusted_base_half, 0)
                ], mode=Mode.SUBTRACT)

            fillet(vertices(), radius=corner_radius)

        extrude(amount=plate_thickness)

        # --- B. The Holes and Slots ---
        with BuildSketch() as holes:

            # Arm holes (wire pass-through + mounting)
            with PolarLocations(radius=arm_radius, count=4, start_angle=45, rotate=True):
                with Locations((wire_hole_offset, 0)):
                    Circle(radius=wire_hole_dia / 2)
                for x_offset in arm_mount_row_offsets:
                    with Locations(
                        (x_offset, arm_mount_col_spacing / 2),
                        (x_offset, -arm_mount_col_spacing / 2)
                    ):
                        Circle(radius=3.0 / 2)

            # Outer edge slots
            for x, y in outer_slot_positions:
                with Locations((x, y)):
                    SlotOverall(outer_slot_height, outer_slot_width, rotation=90)

            # Center slots (rounded rectangles)
            for x, y in center_slot_positions:
                with Locations((x, y)):
                    RectangleRounded(center_slot_width, center_slot_height, center_slot_corner_radius)

            # Cockpit support beam rivets (4.2mm) - from config
            for x, y in cockpit_rivet_positions:
                with Locations((x, y)):
                    Circle(radius=4.2 / 2)

            # Corner rivets (4.2mm) - top plate only
            for x, y in corner_rivet_positions:
                with Locations((x, y)):
                    Circle(radius=4.2 / 2)

            # Electronics mounting holes (3.2mm)
            for x, y in electronics_positions:
                with Locations((x, y)):
                    Circle(radius=3.2 / 2)

            # Single mounting hole (4mm)
            with Locations(single_mount_pos):
                Circle(radius=single_mount_dia / 2)

        extrude(amount=plate_thickness, mode=Mode.SUBTRACT)

    return part.part


# Allow running this file directly for testing
if __name__ == "__main__":
    from ocp_vscode import show
    top_plate = make_top_plate()
    show(top_plate, names=["Top Plate"])
