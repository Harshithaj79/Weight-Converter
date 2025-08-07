''' A simple program that converts your weights into wanted unit (i.e kg,g,pound,ounce,stone)
                                           and 
                  it will also tell your weight on different planets.
'''
conversion_factors = {
    "kg": {"g": 1000, "lb": 2.205, "oz": 35.27, "st": 0.157},
    "g": {"kg": 0.001, "lb": 0.0022, "oz": 0.0353, "st": 0.000157},
    "lb": {"kg": 0.45354, "g": 453.592, "oz": 16, "st": 0.0714},
    "oz": {"kg": 0.0283, "g": 28.35, "lb": 0.0625, "st": 0.00446},
    "st": {"kg": 6.35, "g": 6350.293, "lb": 14, "oz": 224},
}

unit = input("Enter your weight unit (kg/g/lb/oz/st): ").lower()
conunit = input("Enter unit to convert to (kg/g/lb/oz/st): ").lower()
weight = float(input("Enter the weight: "))

if unit == conunit:
    print("Then why did you want to change?")
elif unit in conversion_factors and conunit in conversion_factors[unit]:
    result = weight * conversion_factors[unit][conunit]
    print(f"Converted weight: {result:.3f} {conunit}")
else:
    print("Invalid unit entered.")
planet_factors = {
    "Mercury": 0.38,
    "Venus": 0.91,
    "Earth": 1.00,
    "Mars": 0.38,
    "Jupiter": 2.34,
    "Saturn": 1.06,
    "Uranus": 0.92,
    "Neptune": 1.19,
    "Pluto": 0.06
}
if unit == "kg":  
    print("\nYour weight on different planets:")
    for planet, factor in planet_factors.items():
        print(f"{planet}: {weight * factor:.2f} kg")
else:
    print("\nPlanetary weight calculation works only with input in kilograms.")
