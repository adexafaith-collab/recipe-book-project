from django.shortcuts import render

recipes = [
    {
        "id": 1,
        "name": "Pilau",
        "ingredients": "Rice, Beef, Onions, Pilau Masala",
        "instructions": "Cook beef, fry onions, add spices and rice, then cook until ready."
    },
    {
        "id": 2,
        "name": "Chapati",
        "ingredients": "Flour, Water, Salt, Oil",
        "instructions": "Mix ingredients, knead dough, roll and cook on a pan."
    },
    {
        "id": 3,
        "name": "Vegetable Fried Rice",
        "ingredients": "Rice, Carrots, Peas, Onions",
        "instructions": "Fry vegetables and mix with cooked rice."
    }
]

def home(request):
    return render(request, 'recipes/home.html')
    return render(request, 'home.html')

def recipe_list(request):
    return render(request, 'recipes/recipe_list.html', {'recipes': recipes})

def recipe_detail(request, id):
    recipe = next((r for r in recipes if r['id'] == id), None)
    return render(request, 'recipes/recipe_detail.html', {'recipe': recipe})
