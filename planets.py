from planet_classfile import Planet


planets: dict[str, Planet] = {}


planets["Kerbin"] = Planet(
    name="Kerbin",
    radius=6e5,
    std_grav_param=3.5316e12,
    mass=5.2915158e22
)