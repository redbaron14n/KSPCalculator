class Planet:

    """
    A class representing celestial bodies (including non-planets) in KSP.
    """

    def __init__(self, name: str, radius: float, std_grav_param: float, mass: float):

        """
        Initializes a Planet object.

        :param name: The name of the celestial body.
        :param radius: The radius of the celestial body in meters.
        :param std_grav_param: The standard gravitational parameter (μ) in m^3/s^2.
        :param mass: The mass of the celestial body in kilograms.
        """

        self.name = name
        self.radius = radius
        self.std_grav_param = std_grav_param
        self.mass = mass