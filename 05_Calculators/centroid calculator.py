"""
Ben Raser
CEE1100C - Statics
Python Extra Credit Assignment
12/9/2025
"""

import math

# Centroid functions for shapes
def rectangle_centroid(width, height):
    return width / 2, height / 2

def circle_centroid(radius):
    return 0, 0

def semicircle_centroid(radius, orientation):
    """
    Orientation:
        up = flat edge up
        left = flat edge on left
        etc.
    """

    offset = (4 * radius) / (3 * math.pi)

    if orientation == "down":     # flat side down
        return 0, +offset

    elif orientation == "up":     # flat side up
        return 0, -offset

    elif orientation == "right":  # flat side right
        return -offset, 0

    elif orientation == "left":   # flat side left
        return +offset, 0

    else:
        raise ValueError("Invalid")

def right_triangle_centroid(base, height):
    return base / 3, height / 3


# Area functions
def rectangle_area(width, height):
    return width * height

def circle_area(radius):
    return math.pi * radius**2

def semicircle_area(radius):
    return 0.5 * math.pi * radius**2

def right_triangle_area(base, height):
    return 0.5 * base * height


# Main program
def main():
    shapes = []
    while True:
        shape_type = input("Enter shape (r for rectangle/c for circle/ s for semicircle/t for triangle), or 'done': ").lower()

        if shape_type == "done":
            break

        if shape_type not in ("r", "c", "s", "t"):
            print("Invalid.")
            continue


        # Collect dimensions
        if shape_type == "r":
            w = float(input("Width:"))
            h = float(input("Height:"))
            area = rectangle_area(w, h)
            cx_local, cy_local = rectangle_centroid(w, h)

        elif shape_type == "c":
            r = float(input("Radius:"))
            area = circle_area(r)
            cx_local, cy_local = circle_centroid(r)

        elif shape_type == "s":
            r = float(input("Radius:"))
            orientation = input("Orientation (up/down/left/right):").lower()

            area = semicircle_area(r)
            cx_local, cy_local = semicircle_centroid(r, orientation)

        elif shape_type == "t":
            b = float(input("Base:"))
            h = float(input("Height:"))
            area = right_triangle_area(b, h)
            cx_local, cy_local = right_triangle_centroid(b, h)


        # Positive or negative area?
        sign = input("Positive or Negative (hole)? (+/-):")
        if sign == "-":
            area *= -1


        # Global reference location
        x_ref = float(input("X-coord of reference point for this shape:"))
        y_ref = float(input("Y-coord of reference point for this shape:"))

        # Centroid location in global coordinates
        x_global = x_ref + cx_local
        y_global = y_ref + cy_local

        shapes.append({
            "type": shape_type,
            "area": area,
            "cx": x_global,
            "cy": y_global
        })

        print("Shape added!\n")


    # Compute composite centroid
    total_area = sum(s["area"] for s in shapes)
    sum_Ax = sum(s["area"] * s["cx"] for s in shapes)
    sum_Ay = sum(s["area"] * s["cy"] for s in shapes)

    x_bar = sum_Ax / total_area
    y_bar = sum_Ay / total_area

    # Output
    print("\n=== RESULTS ===\n")
    print(f"Total Area A = {total_area:.4f}")
    print(f"Σ(A·x̄) = {sum_Ax:.4f}")
    print(f"Σ(A·ȳ) = {sum_Ay:.4f}\n")

    print(f"Composite Centroid:")
    print(f"   x̄ = {x_bar:.4f}")
    print(f"   ȳ = {y_bar:.4f}")


if __name__ == "__main__":
    main()