from collections import deque

def convert(amount, from_unit, to_unit, ingredient=None):
    """
    Convert an amount from one unit to another using the UnitConversion table.
    - Supports direct and chained conversions.
    - Automatically handles reverse conversions (factor is inverted).
    """
    from recipes.models import UnitConversion, Unit
    from_category = from_unit.category
    to_category = to_unit.category
    from_unit_name = from_unit.name.lower().strip()
    to_unit_name = to_unit.name.lower().strip()


    if from_unit_name == to_unit_name:
        return amount  # no conversion needed

    # convert to weight if needed
    if from_category == "volume" and to_category == "weight":
        # convert volume to milliliter if needed
        volume_ml = convert(amount, from_unit, Unit.objects.get(name="milliliter"))
        # convert to grams using density (g/cm3 == g/mL)
        grams = volume_ml * ingredient.density
        return convert(grams, Unit.objects.get(name="gram"), to_unit)

    elif from_category == "weight" and from_category == "volume":
        grams = convert(amount, from_unit, Unit.objects.get(name="gram"))
        volume_ml = grams / ingredient.density
        return convert(volume_ml, Unit.objects.get(name="milliliter"), to_unit)

    # Build adjacency list including both directions
    edges = {}
    for c in UnitConversion.objects.all():
        edges.setdefault(c.from_unit, []).append((c.to_unit, c.factor))
        # Add reverse conversion automatically
        if c.factor != 0:
            edges.setdefault(c.to_unit, []).append((c.from_unit, 1 / c.factor))

    # Breadth-first search (BFS) for conversion path
    queue = deque([(from_unit, amount)])
    visited = {from_unit}


    while queue:
        current_unit, current_value = queue.popleft()

        if current_unit == to_unit:
            return current_value

        for neighbor, factor in edges.get(Unit.objects.get(name=current_unit), []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, current_value * factor))

    raise ValueError(f"No conversion path found from {from_unit_name} to {to_unit_name}")

