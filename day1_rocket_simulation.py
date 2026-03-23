thrust = 80000
gravity = 9.8
mass = 10000
fuel_burn = 500

for second in range(10):
    weight = mass * gravity
    net_force = thrust - weight
    acc = net_force / mass
    print("second:", second, "mass:", mass, "acc:", round(acc, 2))
    mass = mass - fuel_burn
