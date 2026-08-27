def get_min_max(numbers):
    minimum = min(numbers)
    maximum = max(numbers)
    return minimum, maximum
scores =[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
low, high = get_min_max(scores)
print(f"lowest: {low}")
print(f"highest: {high}")