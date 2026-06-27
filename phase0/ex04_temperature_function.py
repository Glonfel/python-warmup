def classify_temperature(temp):
    if temp <= 0:
        return "Freezing!"
    elif temp > 30:
        return "Too Hot!"
    else:
        return "Comfortable!"
    
temperatures = [-5, 12, 25, 31, 0]
for temp in temperatures:
    result = classify_temperature(temp)
    print(result)