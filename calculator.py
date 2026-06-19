from planet_classfile import Planet
import math


K_DAY: float = 21600.0 # seconds, the length of a day on Kerbin
K_YEAR: float = 9203545.0 # seconds, the length of a year on Kerbin
STD_GRAV_ACCEL: float = 9.81 # m/s^2, the standard gravitational acceleration on Kerbin


def calc_deltav(isp: float, m0: float, mf: float) -> float:

    """
    Calculates the delta-v (change in velocity) using the Tsiolkovsky rocket equation.

    :param isp: The specific impulse of the engine in seconds.
    :param m0: The initial mass of the spacecraft (including fuel) in kilograms.
    :param mf: The final mass of the spacecraft (after burning fuel) in kilograms.
    :return: The delta-v in meters per second.
    """

    return isp * STD_GRAV_ACCEL * math.log(m0 / mf)


def calc_orb_period(planet: Planet, sma: float) -> float:

    """
    Calculates the orbital period of a spacecraft around a planet using Kepler's third law.

    :param planet: The Planet object representing the celestial body being orbited.
    :param sma: The semi-major axis of the orbit in meters.
    :return: The orbital period in seconds.
    """

    return 2 * math.pi * math.sqrt(sma**3 / planet.std_grav_param)


def calc_ydhms_time(seconds: float) -> tuple[int, int, int, int, float]:

    """
    Converts a time duration in seconds to years, days, hours, minutes, and seconds.

    :param seconds: The time duration in seconds.
    :return: A tuple containing the number of years, days, hours, minutes, and seconds.
    """

    years = int(seconds // K_YEAR)
    seconds %= K_YEAR
    days = int(seconds // K_DAY)
    seconds %= K_DAY
    hours = int(seconds // 3600)
    seconds %= 3600
    minutes = int(seconds // 60)
    seconds %= 60

    return years, days, hours, minutes, seconds