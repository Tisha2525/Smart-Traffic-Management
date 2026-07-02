def calculate_signal(vehicle_count):

    if vehicle_count <= 5:
        return "LOW", 15

    elif vehicle_count <= 10:
        return "MEDIUM", 30

    elif vehicle_count <= 20:
        return "HIGH", 60

    else:
        return "VERY HIGH", 90