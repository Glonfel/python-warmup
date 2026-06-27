temperatures = [-5, 12, 25, 31, 0]
for temp in temperatures:
    if temp <= 0:
        print("Freezing!")
    elif temp > 30:
        print("Too Hot!")
    else:
        print("Comfortable")