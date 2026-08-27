def rectangle_stats(width, height):
    area = width * height
    perimeter = 2 * (width + height)
    return area, perimeter

rect_area, rect_perimeter = rectangle_stats(5, 3)

print(f"rectangle area: {rect_area}")
print(f"rectangle perimeter: {rect_perimeter}")