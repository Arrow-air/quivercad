"""
Assembly of all drone frame components.
"""
from build123d import *
from ocp_vscode import show
import math

from config import plate_thickness, arm_radius
from top_plate import make_top_plate
from mid_plate import make_mid_plate
from cockpit_beams import (
    make_long_beam, make_short_beam,
    position_long_beam, position_short_beam_1, position_short_beam_2,
    tube_outer
)
from battery_walls import (
    make_left_wall, make_right_wall,
    wall_height
)
from bottom_plate import make_bottom_plate

# ==========================================
# ASSEMBLY CONFIGURATION
# ==========================================

# The beams are 40mm tall, sandwiched between plates
# Top plate sits on top of beams, mid plate below
beam_height = tube_outer  # 40mm

# Motor arm connector STEP file
CONNECTOR_STEP = "imported-parts/1411-FoldableConnector.step"

# Arm positions (4 corners at 45° intervals)
arm_angles = [45, 135, 225, 315]  # degrees

# ==========================================
# BUILD ASSEMBLY
# ==========================================

def make_assembly():
    """Create the full drone frame assembly."""

    # Build individual parts
    top = make_top_plate()
    mid = make_mid_plate()
    bottom = make_bottom_plate()
    long_beam = make_long_beam()
    short_beam = make_short_beam()
    left_wall = make_left_wall()
    right_wall = make_right_wall()

    # Import motor arm connector from STEP
    connector = import_step(CONNECTOR_STEP)

    # Position plates
    # Top plate at Z = beam_height (on top of beams)
    top_positioned = top.move(Location((0, 0, beam_height)))

    # Mid plate at Z = -plate_thickness (below beams, which sit at Z=0 to Z=beam_height)
    mid_plate_z = -plate_thickness
    mid_positioned = mid.move(Location((0, 0, mid_plate_z)))

    # Position beams (they sit between the plates)
    long_pos = position_long_beam(long_beam)
    short1_pos = position_short_beam_1(short_beam)
    short2_pos = position_short_beam_2(short_beam)

    # Position battery walls below the mid plate
    # Wall top aligns with mid plate bottom
    wall_z = mid_plate_z - wall_height / 2
    left_wall_pos = left_wall.move(Location((0, 0, wall_z)))
    right_wall_pos = right_wall.move(Location((0, 0, wall_z)))

    # Position bottom plate below the battery walls
    # Bottom plate top surface aligns with bottom of battery walls
    bottom_plate_z = mid_plate_z - wall_height - plate_thickness
    bottom_positioned = bottom.move(Location((0, 0, bottom_plate_z)))

    # Position motor arm connectors at 4 corners
    # Connector is 40mm tall (Z from -20 to +20), needs to sit between plates (Z=0 to Z=40)
    # Connector's local Y=0 is at the mounting base, extends outward in +Y
    connector_z = beam_height / 2  # 20mm - centers the 40mm tall connector between plates

    # Offset inward from arm_radius so inner end touches cockpit beam
    connector_radius_offset = -30  # mm inward from arm_radius

    connectors = []
    for angle in arm_angles:
        rad = math.radians(angle)
        # Position inward from arm_radius, pointing outward
        radius = arm_radius + connector_radius_offset
        x = radius * math.cos(rad)
        y = radius * math.sin(rad)

        # Rotate so connector's +Y points outward at this angle
        rot = Rotation(0, 0, angle - 90)
        pos = Location((x, y, connector_z))
        positioned = connector.located(pos * rot)
        connectors.append(positioned)

    return {
        'top_plate': top_positioned,
        'mid_plate': mid_positioned,
        'bottom_plate': bottom_positioned,
        'long_beam': long_pos,
        'short_beam_1': short1_pos,
        'short_beam_2': short2_pos,
        'left_wall': left_wall_pos,
        'right_wall': right_wall_pos,
        'connector_1': connectors[0],
        'connector_2': connectors[1],
        'connector_3': connectors[2],
        'connector_4': connectors[3],
    }


if __name__ == "__main__":
    parts = make_assembly()

    show(
        parts['top_plate'],
        parts['mid_plate'],
        parts['bottom_plate'],
        parts['long_beam'],
        parts['short_beam_1'],
        parts['short_beam_2'],
        parts['left_wall'],
        parts['right_wall'],
        parts['connector_1'],
        parts['connector_2'],
        parts['connector_3'],
        parts['connector_4'],
        names=["Top Plate", "Mid Plate", "Bottom Plate", "Long Beam", "Short Beam 1", "Short Beam 2",
               "Left Battery Wall", "Right Battery Wall",
               "Connector 1", "Connector 2", "Connector 3", "Connector 4"],
        colors=["lightblue", "lightgreen", "coral", "orange", "yellow", "yellow",
                "steelblue", "steelblue",
                "darkgray", "darkgray", "darkgray", "darkgray"]
    )
