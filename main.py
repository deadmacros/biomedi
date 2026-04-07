import sys

# --- 1. SETTINGS & COLORS ---
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"

print(f"{BLUE}--- BIOMEDICAL PERFORMANCE DASHBOARD v1.0 ---{RESET}\n")

# --- 2. UNBREAKABLE INPUTS (The Guard) ---
try:
    # Basic Metrics
    while True:
        try:
            mass = float(input("Enter weight (kg or g): "))
            if mass > 0: break
            print(f"{RED}Error: Weight must be positive.{RESET}")
        except ValueError:
            print(f"{RED}Error: Use numbers only.{RESET}")

    while True:
        try:
            height = float(input("Enter height (m or cm): "))
            if height > 0: break
            print(f"{RED}Error: Height must be positive.{RESET}")
        except ValueError:
            print(f"{RED}Error: Use numbers only.{RESET}")

    # BMR Specific Metrics
    while True:
        try:
            age = int(input("Enter age (1-120): "))
            if 1 <= age <= 120: break
            print(f"{RED}Error: Age must be between 1 and 120.{RESET}")
        except ValueError:
            print(f"{RED}Error: Enter a whole number for age.{RESET}")

    while True:
        gender = input("Gender (m/f): ").lower()
        if gender in ['m', 'f']: break
        print(f"{RED}Error: Please enter 'm' or 'f'.{RESET}")

except KeyboardInterrupt:
    print("\nSystem Shutdown.")
    sys.exit()

# --- 3. UNIT NORMALIZATION (Your Logic) ---
if height > 10:
    height /= 100 # CM to Meters
if mass > 1000:
    mass /= 1000 # Grams to KG

# --- 4. CALCULATIONS ---
# BMI Logic
bmi = mass / (height ** 2)

# BMR Logic (Mifflin-St Jeor)
height_cm = height * 100
s = 5 if gender == 'm' else -161
bmr = (10 * mass) + (6.25 * height_cm) - (5 * age) + s

# --- 5. THE DASHBOARD OUTPUT ---
print(f"\n{BLUE}================ RESULTS ================{RESET}")
print(f"Final BMI: {bmi:.2f}")

# BMI Category Logic
if bmi < 18.5:
    status = f"{YELLOW}Underweight{RESET}"
    rec = "Increase protein/carb intake and strength train."
elif bmi < 25:
    status = f"{GREEN}Normal Weight{RESET}"
    rec = "Maintain current balanced diet and activity."
elif bmi < 30:
    status = f"{RED}Overweight{RESET}"
    rec = "Increase fiber and cardiovascular exercise."
else:
    status = f"{RED}Obesity{RESET}"
    rec = "Consult a specialist; prioritize daily movement."

print(f"Status:    {status}")
print(f"BMR:       {bmr:.0f} kcal/day (Base metabolic burn)")
print(f"Goal (Loss): {bmr - 500:.0f} kcal/day (For -0.5kg/week)")
print(f"{BLUE}-----------------------------------------{RESET}")
print(f"RECOMMENDED: {rec}")
print(f"{BLUE}========================================={RESET}")