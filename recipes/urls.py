from django.urls import path
from . import views

urlpatterns = [
    path("", views.recipe_list, name="recipe_list"),
    path("recipe/<int:recipe_id>/", views.recipe_detail, name="recipe_detail"),
    path("meal-plan", views.meal_plan, name="meal_plan"),
    path("shopping-list", views.shopping_list, name="shopping_list"),
]

