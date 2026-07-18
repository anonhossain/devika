import json

# ==========================================
# CONSTANTS & CONFIGURATION
# ==========================================
SIZE_CHART_TROUSERS = [
    {"size": "S", "min": 28, "max": 32},
    {"size": "M", "min": 32, "max": 36},
    {"size": "L", "min": 36, "max": 40},
    {"size": "XL", "min": 40, "max": 44},
    {"size": "XXL", "min": 44, "max": 48},
]

SIZE_CHART_UPPER = [
    {"size": "S", "min": 36, "max": 38},
    {"size": "M", "min": 38, "max": 40},
    {"size": "L", "min": 40, "max": 42},
    {"size": "XL", "min": 42, "max": 44},
    {"size": "XXL", "min": 44, "max": 46},
]

SIZE_ORDER = ["S", "M", "L", "XL", "XXL"]

# ==========================================
# SMALL HELPER / UTILITY FUNCTIONS
# ==========================================
def convert_height_to_cm(height_val, unit="cm") -> float:
    if unit.lower() == "cm":
        return float(height_val)
    elif unit.lower() in ["ft", "feet", "imperial"]:
        if isinstance(height_val, (tuple, list)):
            feet, inches = height_val
            return (feet * 12 + inches) * 2.54
        return height_val * 30.48
    return float(height_val)

def convert_weight_to_kg(weight_val, unit="kg") -> float:
    if unit.lower() == "lbs":
        return float(weight_val) * 0.45359237
    return float(weight_val)

def map_inches_to_size(inches: float, size_chart: list) -> str:
    if inches < size_chart[0]["min"]:
        return size_chart[0]["size"]
    for entry in size_chart:
        if entry["min"] <= inches < entry["max"]:
            return entry["size"]
    return size_chart[-1]["size"]

def adjust_size_for_fit(base_size: str, fitting_style: str) -> str:
    try:
        current_idx = SIZE_ORDER.index(base_size)
    except ValueError:
        return base_size

    fit = fitting_style.lower()
    if fit == "fitted":
        new_idx = max(0, current_idx - 1)
    elif fit == "relaxed":
        new_idx = min(len(SIZE_ORDER) - 1, current_idx + 1)
    else:
        new_idx = current_idx
    return SIZE_ORDER[new_idx]

# ==========================================
# ORCHESTRATION FUNCTIONS
# ==========================================
def lower_body_size(height, weight, body_type, fitting_style, height_unit="cm", weight_unit="kg") -> str:
    cm = convert_height_to_cm(height, height_unit)
    kg = convert_weight_to_kg(weight, weight_unit)
    waist_inches = (kg / cm) * 100 * 0.9
    
    b_type = body_type.lower()
    if b_type == "slim":
        waist_inches -= 2.5
    elif b_type == "broad":
        waist_inches += 3.0
        
    base_size = map_inches_to_size(waist_inches, SIZE_CHART_TROUSERS)
    return adjust_size_for_fit(base_size, fitting_style)

def upper_body_size(height, weight, body_type, fitting_style, height_unit="cm", weight_unit="kg") -> str:
    cm = convert_height_to_cm(height, height_unit)
    kg = convert_weight_to_kg(weight, weight_unit)
    
    b_type = body_type.lower()
    if b_type == "slim":
        multiplier = 2.2
    elif b_type == "broad":
        multiplier = 2.6
    else:
        multiplier = 2.4
        
    chest_inches = kg * multiplier
    
    if cm < 170:
        chest_inches -= 1.0
    elif cm > 185:
        chest_inches += 1.5
        
    base_size = map_inches_to_size(chest_inches, SIZE_CHART_UPPER)
    return adjust_size_for_fit(base_size, fitting_style)

if __name__ == "__main__":
    customer_height = 175
    customer_weight = 75
    customer_body_type = "regular"
    customer_fit_style = "regular"

    # Fixed local variable name conflict (was overwriting function names)
    res_lower = lower_body_size(customer_height, customer_weight, customer_body_type, customer_fit_style)
    res_upper = upper_body_size(customer_height, customer_weight, customer_body_type, customer_fit_style)

    report_data = {
        "customer_inputs": {
            "height_cm": customer_height,
            "weight_kg": customer_weight,
            "body_type": customer_body_type,
            "fitting_style": customer_fit_style
        },
        "sizing_results": {
            "calculated_trouser_size": res_lower,
            "calculated_upper_body_size": res_upper
        }
    }
    print(json.dumps(report_data, indent=4))