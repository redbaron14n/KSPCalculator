from planet_classfile import Planet


planets: dict[str, Planet] = {}


planets["Kerbol"] = Planet(
    name="Kerbol",
    radius=261.6e6,
    std_grav_param=1.1723328e18,
    mass=17.565459e27,
    sma = 0,
    apoapsis = 0,
    periapsis = 0
)


planets["Kerbin"] = Planet(
    name="Kerbin",
    radius=600e3,
    std_grav_param=3.5316e12,
    mass=52.915158e21,
    sma = 13.599840256e9,
    apoapsis = 13.599840256e9,
    periapsis = 13.599840256e9
)


planets["Duna"] = Planet(
    name="Duna",
    radius = 320e3,
    std_grav_param = 301.36321e9,
    mass = 4.5154270e21,
    sma = 20.726155264e9,
    apoapsis = 21.783189163e9,
    periapsis = 19.669121365e9
)