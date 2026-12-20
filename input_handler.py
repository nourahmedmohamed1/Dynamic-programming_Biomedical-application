"""Input validation and sample biomedical meal data (Member 1)."""


def validate_single_meal(name, calories, carbs, nutrition):
    """Validate and normalize one meal entry."""
    clean_name = str(name).strip()
    if not clean_name:
        raise ValueError("Meal name cannot be empty.")

    try:
        cal = int(calories)
        carb = int(carbs)
        nutr = float(nutrition)
    except (TypeError, ValueError):
        raise ValueError("Calories, carbs, and nutrition score must be numeric.")

    if cal < 0 or carb < 0 or nutr < 0:
        raise ValueError("Calories, carbs, and nutrition score must be non-negative.")

    return {
        "name": clean_name,
        "calories": cal,
        "carbs": carb,
        "nutrition": nutr,
    }


def validate_inputs(meals, params):
    """Validate meal list and daily clinical limits."""
    if not meals or not isinstance(meals, list):
        raise ValueError("Please provide at least one meal.")

    if not isinstance(params, dict):
        raise ValueError("Parameters must be a dictionary.")

    if "max_calories" not in params or "max_carbs" not in params:
        raise ValueError("Both max_calories and max_carbs are required.")

    try:
        max_cal = int(params["max_calories"])
        max_carb = int(params["max_carbs"])
    except (TypeError, ValueError):
        raise ValueError("Calorie and carb limits must be whole numbers.")

    if max_cal < 0 or max_carb < 0:
        raise ValueError("Calorie and carb limits cannot be negative.")

    if max_cal > 5000 or max_carb > 1000:
        raise ValueError("Limits exceed realistic daily range (max 5000 kcal, 1000g carbs).")

    cleaned_meals = []
    for meal in meals:
        if not isinstance(meal, dict):
            raise ValueError("Each meal must be a dictionary.")
        cleaned_meals.append(
            validate_single_meal(
                meal.get("name", ""),
                meal.get("calories"),
                meal.get("carbs"),
                meal.get("nutrition"),
            )
        )

    cleaned_params = {"max_calories": max_cal, "max_carbs": max_carb}
    return cleaned_meals, cleaned_params


def generate_sample_data():
    """Return a realistic diabetic daily meal dataset and default limits."""
    meals = [
        {"name": "Grilled Salmon", "calories": 360, "carbs": 5, "nutrition": 92.0},
        {"name": "Quinoa Salad", "calories": 280, "carbs": 38, "nutrition": 76.0},
        {"name": "Greek Yogurt", "calories": 150, "carbs": 12, "nutrition": 64.0},
        {"name": "Chicken Breast", "calories": 310, "carbs": 4, "nutrition": 85.0},
        {"name": "Lentil Soup", "calories": 230, "carbs": 34, "nutrition": 72.0},
        {"name": "Oatmeal & Berries", "calories": 290, "carbs": 46, "nutrition": 68.0},
        {"name": "Avocado Egg Toast", "calories": 340, "carbs": 26, "nutrition": 79.0},
        {"name": "Steamed Broccoli", "calories": 90, "carbs": 14, "nutrition": 54.0},
    ]
    params = {"max_calories": 1200, "max_carbs": 110}
    return meals, params
