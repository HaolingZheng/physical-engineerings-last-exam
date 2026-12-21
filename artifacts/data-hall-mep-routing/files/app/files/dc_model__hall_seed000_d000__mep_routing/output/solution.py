import ifcopenshell
import numpy as np

# Hardcoded data from drawings
# ... (all coordinates, sizes, elevations)

# Create IFC project
current_project = ifcopenshell.file()

# Add structural columns, racks, CRAHs, PDUs, etc.
# ... (modeling code here)

# Route services
# ... (routing logic here)

# Check clashes and compliance
# ... (validation code here)

# Write IFC file
current_project.write("output/model.ifc")