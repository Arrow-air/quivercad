"""
Shared configuration for the drone frame assembly.
All dimensions in millimeters.
"""
import math

# ==========================================
# FRAME DIMENSIONS
# ==========================================
frame_width = 300.0
frame_height = 300.0
plate_thickness = 1.0
chamfer_size = 20.0
corner_radius = 5.0

# ==========================================
# DERIVED DIMENSIONS
# ==========================================
half_w = frame_width / 2
half_h = frame_height / 2
virtual_corner_dist = math.sqrt(half_w**2 + half_h**2)
arm_radius = virtual_corner_dist - 40.642

# ==========================================
# ARM MOUNTING (shared by all plates)
# ==========================================
wire_hole_dia = 20.0
wire_hole_offset = -15.0
arm_mount_col_spacing = 34.0
arm_mount_row_offsets = [-24.0, 0.0, 16.0]

# ==========================================
# OUTER EDGE SLOTS (shared by top and mid plates)
# ==========================================
outer_slot_width = 13.0
outer_slot_height = 27.0
outer_slot_positions = [
    (135.0, -20.0), (135.0, 20.0),
    (-135.0, -20.0), (-135.0, 20.0)
]

# ==========================================
# COCKPIT SUPPORT BEAM RIVETS (shared by top and mid plates)
# 4.2mm diameter holes in diagonal pattern
# ==========================================
cockpit_rivet_positions = [
    (-95.46, -95.46), (-90.15, 90.15), (90.15, -90.15), (95.46, 95.46),
    (-63.64, -63.64), (-58.33, 58.33), (58.33, -58.33), (63.64, 63.64),
    (-31.82, -31.82), (-26.51, 26.51), (26.51, -26.51), (31.82, 31.82),
    (0.0, 0.0)
]
