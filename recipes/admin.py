from django.contrib import admin

# Register your models here.
from .models import Ingredient, Recipe, RecipeIngredient, Unit, IngredientUnitConversion 

admin.site.register(Unit)
admin.site.register(Ingredient)
admin.site.register(Recipe)
admin.site.register(RecipeIngredient)
admin.site.register(IngredientUnitConversion)
