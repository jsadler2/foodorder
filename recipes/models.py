from django.db import models
import math


class Unit(models.Model):
    """Controlled vocabulary for measurement units."""

    name = models.CharField(max_length=50, unique=True)  # e.g., "cup"
    plural_name = models.CharField(max_length=50, blank=True, null=True)  # e.g., "cups"
    abbreviation = models.CharField(max_length=50, blank=True, null=True)  # e.g., "cu"
    category = models.CharField(
        max_length=50, blank=True, null=True, help_text="e.g., volume, weight, count"
    )

    def __str__(self):
        return self.name


class PackageUnit(models.Model):
    name = models.CharField(max_length=100)  # e.g., "26 oz carton"
    purchase_unit = models.ForeignKey(Unit, on_delete=models.CASCADE)
    quantity = models.FloatField(help_text="Amount of purchase_unit per package")
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Ingredient(models.Model):
    name = models.CharField(max_length=100)
    purchase_unit = models.ForeignKey(
        Unit, on_delete=models.PROTECT, blank=True, null=True
    )
    category = models.CharField(max_length=50, blank=True, null=True)
    density  = models.FloatField(
        help_text="in g/mL"
    )
    package_unit = models.ForeignKey(PackageUnit, on_delete=models.SET_NULL, null=True, related_name="package_ingredients")

    def __str__(self):
        return f"{self.name}"


class Recipe(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    instructions = models.TextField(blank=True, null=True)
    n_servings = models.FloatField(default=4.0)

    def __str__(self):
        return self.name


class RecipeIngredient(models.Model):
    recipe = models.ForeignKey(
        Recipe, on_delete=models.CASCADE, related_name="ingredients"
    )
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
    unit = models.ForeignKey(
        Unit,
        on_delete=models.PROTECT,
        related_name="ingredients",
        null=True,
        blank=True,
    )
    quantity = models.FloatField()

    def to_purchase_unit(self):
        """Convert this ingredient to its purchase unit quantity."""
        purchase_unit = self.ingredient.purchase_unit
        if self.unit == purchase_unit or not self.unit:
            return self.quantity
        # look up conversion
        conversion = IngredientUnitConversion.objects.filter(
            ingredient=self.ingredient, from_unit=self.unit, to_unit=purchase_unit
        ).first()
        if conversion:
            return self.quantity * conversion.factor
        # fallback if no conversion found
        return self.quantity


    def to_package_unit(self):
        """Convert this ingredient to its purchase unit quantity."""
        purchase_quantity = self.to_purchase_unit()
        package_unit = self.ingredient.package_unit
        num_packages = math.ceil(purchase_quantity/package_unit.quantity)

        return self.quantity

    def __str__(self):
        return (
            f"{self.quantity} {self.unit} {self.ingredient.name} for {self.recipe.name}"
        )


class UnitConversion(models.Model):
    """Defines how to convert between units."""

    from_unit = models.ForeignKey(
        Unit, on_delete=models.CASCADE, related_name="conversions_from"
    )
    to_unit = models.ForeignKey(
        Unit, on_delete=models.CASCADE, related_name="conversions_to"
    )
    factor = models.FloatField(
        help_text="Multiply by this factor to convert FROM 'from_unit' TO 'to_unit'"
    )
    note = models.CharField(max_length=50)

    class Meta:
        unique_together = ("from_unit", "to_unit")

    def __str__(self):
        return f"1 {self.from_unit}  = {self.factor:g} {self.to_unit}"
