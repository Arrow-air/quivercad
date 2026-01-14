"""
Mid plate for the drone frame.
"""
from build123d import *
from config import *

# ==========================================
# MID PLATE SPECIFIC DIMENSIONS
# ==========================================

# Bottom rectangular notch (instead of V-tail)
notch_half_width = 85.0  # x from -85 to 85
notch_top_y = -126.7     # top of notch
notch_bottom_fillet = 5.0  # fillet where notch meets plate edge
notch_top_fillet = 2.0     # fillet at top corners of notch

# Center slot (trapezoid shape - wider at bottom, narrower at top)
# These are the corner positions BEFORE filleting
center_slot_bottom_corners = [(-53.29, -93.29), (53.29, -93.29)]  # 2mm fillet
center_slot_top_corners = [(-21.46, -61.46), (21.46, -61.46)]     # 5mm fillet
center_slot_top_fillet = 5.0
center_slot_bottom_fillet = 2.0

# Note: cockpit_rivet_positions imported from config.py

# Battery wall rivet holes (4.2mm) - 5 per side at x=±135
battery_wall_rivet_positions = [
    (-135.0, -80.0), (-135.0, -40.0), (-135.0, 0.0), (-135.0, 40.0), (-135.0, 80.0),
    (135.0, -80.0), (135.0, -40.0), (135.0, 0.0), (135.0, 40.0), (135.0, 80.0),
]

# PCB mounting holes (4.2mm) - not rivets
pcb_mount_positions = [
    (0.0, -52.0),        # center
    (-91.0, -144.0),     # bottom left
    (91.0, -144.0),      # bottom right
]

# Electronics mounting holes (3.2mm diameter) - 3 at top
electronics_positions = [
    (-20.0, 142.5), (0.0, 142.5), (20.0, 142.5)
]


def make_mid_plate() -> Part:
    """Create the mid plate geometry."""

    with BuildPart() as part:

        # --- A. The Silhouette (Outline + Bottom Notch) ---
        with BuildSketch() as profile:
            Rectangle(frame_width, frame_height)
            chamfer(vertices(), length=chamfer_size)

            # Bottom rectangular notch - use Rectangle positioned at bottom
            notch_height = half_h + notch_top_y  # from -150 to notch_top_y
            with Locations((0, -half_h + notch_height/2)):
                Rectangle(notch_half_width * 2, notch_height, mode=Mode.SUBTRACT)

            # Apply fillets - corner_radius for main corners, notch gets its own treatment
            # The global fillet will handle the main chamfer corners
            fillet(vertices(), radius=corner_radius)

        extrude(amount=plate_thickness)

        # --- B. The Holes and Slots ---
        with BuildSketch() as holes:

            # Arm mounting holes only (no wire pass-through on mid plate)
            with PolarLocations(radius=arm_radius, count=4, start_angle=45, rotate=True):
                for x_offset in arm_mount_row_offsets:
                    with Locations(
                        (x_offset, arm_mount_col_spacing / 2),
                        (x_offset, -arm_mount_col_spacing / 2)
                    ):
                        Circle(radius=3.0 / 2)

            # Outer edge slots - same as top plate
            for x, y in outer_slot_positions:
                with Locations((x, y)):
                    SlotOverall(outer_slot_height, outer_slot_width, rotation=90)

            # Center slot (trapezoid - wider at bottom, narrower at top)
            # Use explicit corner coordinates from STEP file
            slot_pts = [
                center_slot_bottom_corners[0],  # (-53.29, -93.29)
                center_slot_top_corners[0],     # (-21.46, -61.46)
                center_slot_top_corners[1],     # (21.46, -61.46)
                center_slot_bottom_corners[1],  # (53.29, -93.29)
            ]
            with BuildLine():
                Polyline(slot_pts + [slot_pts[0]])
            slot_face = make_face()
            # Apply uniform fillet (average of top and bottom radii)
            fillet(slot_face.vertices(), radius=3.5)

            # Cockpit support beam rivets (4.2mm)
            for x, y in cockpit_rivet_positions:
                with Locations((x, y)):
                    Circle(radius=4.2 / 2)

            # Battery wall rivets (4.2mm)
            for x, y in battery_wall_rivet_positions:
                with Locations((x, y)):
                    Circle(radius=4.2 / 2)

            # PCB mounting holes (4.2mm)
            for x, y in pcb_mount_positions:
                with Locations((x, y)):
                    Circle(radius=4.2 / 2)

            # Electronics mounting holes (3.2mm)
            for x, y in electronics_positions:
                with Locations((x, y)):
                    Circle(radius=3.2 / 2)

        extrude(amount=plate_thickness, mode=Mode.SUBTRACT)

    return part.part


# Allow running this file directly for testing
if __name__ == "__main__":
    from ocp_vscode import show
    mid_plate = make_mid_plate()
    show(mid_plate, names=["Mid Plate"])
