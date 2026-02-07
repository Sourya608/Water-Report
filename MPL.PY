import matplotlib.pyplot as plt

# -------- INPUT SECTION --------
print("SMART WATER USAGE ANALYZER\n")

members = int(input("Enter number of family members: "))

# Daily activity frequency (per person)
bath_freq = int(input("Baths per person per day: "))
wash_freq = int(input("Washing clothes per day: "))
cook_freq = int(input("Cooking times per day: "))

# Flow rates (liters)
bath_flow = float(input("Water used per bath (liters): "))
wash_flow = float(input("Water used per wash (liters): "))
cook_flow = float(input("Water used per cooking (liters): "))

# Water tariff
cost_per_liter = float(input("Enter water cost per liter: "))

# -------- CALCULATION SECTION --------
bath_water = members * bath_freq * bath_flow
wash_water = wash_freq * wash_flow
cook_water = cook_freq * cook_flow

daily_water = bath_water + wash_water + cook_water
monthly_water = daily_water * 30
monthly_cost = monthly_water * cost_per_liter

# -------- OUTPUT SECTION --------
print("\n----- WATER USAGE REPORT -----")
print(f"Daily Water Usage: {daily_water:.2f} liters")
print(f"Monthly Water Usage: {monthly_water:.2f} liters")
print(f"Estimated Monthly Cost: ₹{monthly_cost:.2f}")

# -------- VISUALIZATION SECTION --------
activities = ['Bathing', 'Washing', 'Cooking']
usage = [bath_water, wash_water, cook_water]

plt.bar(activities, usage, color=['blue', 'green', 'orange'])
plt.xlabel("Activities")
plt.ylabel("Water Usage (liters)")
plt.title("Daily Water Usage by Activity")
plt.show()

# -------- CONSERVATION TIPS --------
print("\n----- WATER CONSERVATION TIPS -----")
if bath_water > wash_water and bath_water > cook_water:
    print("- Consider using low-flow showerheads.")
if wash_water > 100:
    print("- Wash clothes in full loads.")
print("- Fix leaking taps.")
print("- Turn off water when not in use.")