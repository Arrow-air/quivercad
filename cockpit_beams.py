"""
Cockpit support beams for the drone frame.
These are laser-cut 40x40mm aluminum tubes that criss-cross between
the top and mid plates, secured with rivets.
"""
from build123d import *
from config import *
import math

# ==========================================
# BEAM DIMENSIONS
# ==========================================
tube_outer = 40.0
tube_wall = 1.0
tube_inner = tube_outer - 2 * tube_wall

# Beam lengths (from STEP analysis)
long_beam_length = 289.18
short_beam_length = 124.19

# Rivet hole diameter
rivet_hole_dia = 4.2

# Weight reduction cutout parameters
# Rounded rectangular slots between rivet positions
cutout_width = 26.0   # width of slot (leaves ~7mm margin on each side of 40mm tube)
cutout_length = 25.0  # length of slot along beam axis
cutout_fillet = 5.0   # corner radius

# The beams run at 45° diagonals across the plate
# Long beam: from (-95,-95) direction to (95,95) direction
# Short beams: from (-90,90) direction to (90,-90) direction (split at center)

# Rivet positions along the long beam (relative to beam center)
# These correspond to cockpit_rivet_positions on the main diagonal
long_beam_rivets_y = [
    # Distance from beam center along its length
    -135.0,  # near (-95.46, -95.46)
    -90.0,   # near (-63.64, -63.64)
    -45.0,   # near (-31.82, -31.82)
    0.0,     # center (0, 0)
    45.0,    # near (31.82, 31.82)
    90.0,    # near (63.64, 63.64)
    135.0,   # near (95.46, 95.46)
]

# Rivet positions along short beams
short_beam_rivets_y = [
    -45.0,   # near end
    0.0,     # middle
    45.0,    # near center crossing
]

def calculate_cutout_positions(rivet_positions: list[float]) -> list[float]:
    """
    Calculate cutout positions centered between each pair of adjacent rivet holes.
    Returns Y positions for the center of each cutout slot.
    """
    sorted_rivets = sorted(rivet_positions)
    cutout_positions = []
    for i in range(len(sorted_rivets) - 1):
        # Center point between adjacent rivets
        center_y = (sorted_rivets[i] + sorted_rivets[i + 1]) / 2
        cutout_positions.append(center_y)
    return cutout_positions



def make_tube_profile() -> Sketch:
    """Create the 40x40mm tube cross-section profile."""
    with BuildSketch() as profile:
        Rectangle(tube_outer, tube_outer)
        Rectangle(tube_inner, tube_inner, mode=Mode.SUBTRACT)
    return profile.sketch


def make_beam(length: float, rivet_positions: list[float]) -> Part:
    """
    Create a beam of given length with rivet holes and weight reduction cutouts.
    Beam runs along the Y axis, centered at origin.
    Cutouts are automatically placed between rivet holes.
    """
    with BuildPart() as beam:
        # Create the tube by extruding the profile
        with BuildSketch():
            Rectangle(tube_outer, tube_outer)
            Rectangle(tube_inner, tube_inner, mode=Mode.SUBTRACT)
        extrude(amount=length)

    # The beam is extruded along Z, we need to rotate it to run along Y
    result = beam.part.rotate(Axis.X, 90).move(Location((0, length/2, tube_outer/2)))

    # Calculate cutout positions (centered between adjacent rivets)
    cutout_positions = calculate_cutout_positions(rivet_positions)

    # Add rivet holes and weight reduction cutouts
    with BuildPart() as final_beam:
        add(result)

        # Rivet holes through top face (Z = tube_outer)
        with BuildSketch(Plane.XY.offset(tube_outer)):
            for y_pos in rivet_positions:
                with Locations((0, y_pos)):
                    Circle(radius=rivet_hole_dia / 2)
        extrude(amount=-tube_wall, mode=Mode.SUBTRACT)

        # Rivet holes through bottom face (Z = 0)
        with BuildSketch(Plane.XY):
            for y_pos in rivet_positions:
                with Locations((0, y_pos)):
                    Circle(radius=rivet_hole_dia / 2)
        extrude(amount=tube_wall, mode=Mode.SUBTRACT)

        # Weight reduction slots - rounded rectangles centered between rivet holes
        # Top face (Z = tube_outer)
        with BuildSketch(Plane.XY.offset(tube_outer)):
            for y_pos in cutout_positions:
                with Locations((0, y_pos)):
                    RectangleRounded(cutout_width, cutout_length, cutout_fillet)
        extrude(amount=-tube_wall, mode=Mode.SUBTRACT)

        # Bottom face (Z = 0)
        with BuildSketch(Plane.XY):
            for y_pos in cutout_positions:
                with Locations((0, y_pos)):
                    RectangleRounded(cutout_width, cutout_length, cutout_fillet)
        extrude(amount=tube_wall, mode=Mode.SUBTRACT)

        # Right side face (X = tube_outer/2)
        side_plane_right = Plane.YZ.offset(tube_outer / 2)
        with BuildSketch(side_plane_right):
            for y_pos in cutout_positions:
                with Locations((y_pos, tube_outer / 2)):
                    RectangleRounded(cutout_length, cutout_width, cutout_fillet)
        extrude(amount=-tube_wall, mode=Mode.SUBTRACT)

        # Left side face (X = -tube_outer/2)
        side_plane_left = Plane.YZ.offset(-tube_outer / 2)
        with BuildSketch(side_plane_left):
            for y_pos in cutout_positions:
                with Locations((y_pos, tube_outer / 2)):
                    RectangleRounded(cutout_length, cutout_width, cutout_fillet)
        extrude(amount=tube_wall, mode=Mode.SUBTRACT)

    return final_beam.part


def make_long_beam() -> Part:
    """Create the long cockpit support beam."""
    return make_beam(long_beam_length, long_beam_rivets_y)


def make_short_beam() -> Part:
    """Create a short cockpit support beam."""
    return make_beam(short_beam_length, short_beam_rivets_y)


def position_long_beam(beam: Part) -> Part:
    """Position the long beam on the diagonal from (-,-) to (+,+)."""
    # Beam runs along Y axis, rotate -45° to align with (-,-) to (+,+) diagonal
    # Then ensure it's centered at origin
    positioned = beam.rotate(Axis.Z, -45)
    # The beam is already centered on Y, rotation keeps it centered
    return positioned


def position_short_beam_1(beam: Part) -> Part:
    """Position first short beam on diagonal from (-,+) toward center."""
    # Rotate 45° to align with (-,+) to (+,-) diagonal
    positioned = beam.rotate(Axis.Z, 45)
    # Center beam at middle rivet position (-58.33, 58.33)
    # This aligns the beam's rivets with cockpit_rivet_positions and
    # positions the inner end to butt up against the long beam
    offset = (90.15 + 26.51) / 2  # = 58.33, the x/y coordinate
    return positioned.move(Location((-offset, offset, 0)))


def position_short_beam_2(beam: Part) -> Part:
    """Position second short beam on diagonal from (+,-) toward center."""
    positioned = beam.rotate(Axis.Z, 45)
    # Center beam at middle rivet position (58.33, -58.33)
    offset = (90.15 + 26.51) / 2  # = 58.33, the x/y coordinate
    return positioned.move(Location((offset, -offset, 0)))


# Allow running this file directly for testing
if __name__ == "__main__":
    from ocp_vscode import show

    long = make_long_beam()
    short = make_short_beam()

    # Position them
    long_pos = position_long_beam(long)
    short1_pos = position_short_beam_1(short)
    short2_pos = position_short_beam_2(short)

    show(
        long_pos, short1_pos, short2_pos,
        names=["Long Beam", "Short Beam 1", "Short Beam 2"],
        colors=["orange", "yellow", "yellow"]
    )
