from planet_classfile import Planet
from planets import planets
import math


K_DAY: float = 21600.0 # seconds, the length of a day on Kerbin
K_YEAR: float = 9203545.0 # seconds, the length of a year on Kerbin
STD_GRAV_ACCEL: float = 9.81 # m/s^2, the standard gravitational acceleration on Kerbin


def calc_deltav(isp: float, m0: float, mf: float) -> float:

    """
    Calculates the delta-v using the Tsiolkovsky rocket equation.

    :param isp: The specific impulse of the engine in seconds.
    :param m0: The initial mass of the spacecraft in kilograms.
    :param mf: The final mass of the spacecraft in kilograms.
    :return: The delta-v in meters per second.
    """

    if any(x < 0 for x in [isp, m0, mf]):
        raise ValueError("All parameters must be positive.")
    if m0 < mf:
        raise ValueError("Initial mass must be greater than or equal to final mass.")
    return isp * STD_GRAV_ACCEL * math.log(m0 / mf)


def calc_orb_period(planet: Planet, sma: float) -> float:

    """
    Calculates the orbital period of a spacecraft around a body using Kepler's third law.

    :param planet: The Planet object representing the celestial body being orbited.
    :param sma: The semi-major axis of the orbit in meters.
    :return: The orbital period in seconds.
    """

    if sma <= planet.radius:
        raise ValueError("Semi-major axis must be greater than the body's radius.")
    return 2 * math.pi * math.sqrt(sma**3 / planet.std_grav_param)


def calc_ydhms_time(seconds: float) -> tuple[int, int, int, int, float]:

    """
    Converts a time duration in seconds to years, days, hours, minutes, and seconds.

    :param seconds: The time duration in seconds.
    :return: A tuple containing the number of years, days, hours, minutes, and seconds.
    """

    if seconds < 0:
        raise ValueError("Time duration must be positive.")
    years = int(seconds // K_YEAR)
    seconds %= K_YEAR
    days = int(seconds // K_DAY)
    seconds %= K_DAY
    hours = int(seconds // 3600)
    seconds %= 3600
    minutes = int(seconds // 60)
    seconds %= 60
    return years, days, hours, minutes, seconds


def calc_hohmann(planet: Planet, alt1: float, alt2: float) -> tuple[float, float]:

    """
    Calculates the delta-v required for a Hohmann transfer between two circular orbits around a body.

    :param planet: The Planet object representing the celestial body being orbited.
    :param alt1: The altitude of the initial orbit in meters.
    :param alt2: The altitude of the final orbit in meters.
    :return: A tuple containing the delta-v for the first burn and the second burn in meters per second.
    """

    if any(x < 0 for x in [alt1, alt2]):
        raise ValueError("Orbital altitudes must be positive.")
    r1 = planet.radius + alt1
    r2 = planet.radius + alt2
    sma = (r1 + r2) / 2
    delta_v1 = math.sqrt(planet.std_grav_param / r1) * abs(math.sqrt(r2 / sma) - 1)
    delta_v2 = math.sqrt(planet.std_grav_param / r2) * abs(math.sqrt(r1 / sma) - 1)
    return delta_v1, delta_v2


def calc_res_orbit(planet: Planet, alt: float, num_sat: int, dive: bool = False) -> tuple[float, float, float]:

    """
    Given the altitude of a circular orbit around a body, calculates the altitude and orbital period of a resonant orbit that is just slower or faster than the original orbit to allow for staggered insertions of satellites into the circular orbit. Also calculates the delta-v required to transition from the resonant orbit to the desired circular orbit.

    :param planet: The Planet object representing the celestial body being orbited.
    :param alt: The altitude of the satellites' orbit in meters.
    :param num_sat: The number of satellites to be placed into the desired orbit.
    :param dive: A boolean indicating whether the resonant orbit should be a "dive" orbit with apoapsis at the desired altitude (True). Default is False with periapsis at the desired altitude.
    :return: A tuple containing the apoapsis (periapsis if dive is True) of the resonant orbit in meters, its orbital period in seconds, and the delta-v to inject into the desired orbit from the resonant orbit.
    """

    if alt < 0:
        raise ValueError("Orbital altitude must be positive.")
    if num_sat < 2:
        raise ValueError("Number of satellites must be at least 2.")
    mod = 0
    if dive:
        mod = 2
    period_factor = (num_sat + 1 - mod) / num_sat # If dive: (n-1)/n, else: (n+1)/n
    sma = (planet.radius + alt) * period_factor ** (2 / 3)
    res_alt = 2 * (sma - planet.radius) - alt
    period = calc_orb_period(planet, sma)
    delta_v = calc_hohmann(planet, res_alt, alt)[1]
    return res_alt, period, delta_v


def calc_transfer_time(body1: Planet, body2: Planet) -> float:

    """
    Calculates the time required for a Hohmann transfer between two bodies using their semi-major axes.

    :param body1: The Planet object representing the departure body.
    :param body2: The Planet object representing the destination body.
    :return: The time required for the transfer in seconds.
    """

    if body1 is body2:
        raise ValueError("The two bodies must be different.")
    if body1.parent is None:
        raise ValueError("The two bodies must orbit a parent.")
    if body1.parent is not body2.parent:
        raise ValueError("The two bodies must orbit the same parent.")
    if body1.sma is None or body2.sma is None:
        raise ValueError("The semi-major axes of the two bodies must be set.")
    sma = (body1.sma + body2.sma) / 2
    parent = planets[body1.parent]
    period = calc_orb_period(parent, sma)
    return period / 2


def calc_lunar_transfer_time(planet: Planet, init_alt: float, moon: Planet, final_alt: float) -> float:

    """
    Calculates the time required for a Hohmann transfer from an orbital altitude around a parent body to a given orbital altitude around one of its satellites.

    :param planet: The Planet object representing the parent body.
    :param init_alt: The initial orbital altitude around the parent body in meters.
    :param moon: The Planet object representing the satellite.
    :param final_alt: The final orbital altitude around the satellite in meters.
    :return: The time required for the transfer in seconds.
    """

    if planet is moon:
        raise ValueError("The parent body and the satellite must be different.")
    if planet.name is not moon.parent:
        raise ValueError("The satellite must orbit the parent body.")
    if init_alt < 0:
        raise ValueError("The initial orbital altitude must be positive.")
    if final_alt < 0:
        raise ValueError("The final orbital altitude must be positive.")
    if moon.sma is None:
        raise ValueError("The semi-major axis of the satellite must be set.")
    sma = (init_alt + planet.radius + moon.sma + moon.radius + final_alt) / 2
    period = calc_orb_period(planet, sma)
    return period / 2


def calc_ang_displacement(planet: Planet, time: float, rad: bool = False) -> float:

    """
    Assuming circular orbits, calculates the angular displacement of a body over a given time.

    :param planet: The Planet object representing the celestial body.
    :param time: The time over which to calculate the angular displacement.
    :param rad: A boolean indicating whether the result should be in radians (True) or degrees (False). Default is False.
    :return: The angular displacement.
    """

    if planet.sma is None:
        raise ValueError("The semi-major axis of the body must be set.")
    period = calc_orb_period(planet, planet.sma)
    rads_travelled = 2 * math.pi * time / period
    displacement = rads_travelled % (2 * math.pi)
    if displacement > math.pi:
        displacement -= 2 * math.pi
    if not rad:
        displacement = math.degrees(displacement)
    return displacement


time = calc_lunar_transfer_time(planets["Kerbin"], 80e3, planets["Minmus"], 2e6)
print(calc_ydhms_time(time))
print(calc_ang_displacement(planets["Minmus"], time))