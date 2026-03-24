thrust = 800000
mass = 10000
gravity = 9.8

# Max-Q condition
velocity = 400
rho = 0.6
Cd = 0.3
A = 1

weight = mass * gravity
drag = 0.5 * rho * velocity**2 * Cd * A
net_force = thrust - weight - drag
acc = net_force / mass

print("=== Rocket Ascent Simulation ===")
print("Velocity:", velocity, "m/s")
print("Weight:", round(weight, 2), "N")
print("Drag:", round(drag, 2), "N")
print("Net Force:", round(net_force, 2), "N")
print("Acceleration:", round(acc, 2), "m/s2")
