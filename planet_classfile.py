class Planet:

    """
    A class representing celestial bodies (including non-planets) in KSP.
    """

    def __init__(
            self,
            name: str,
            parent: str | None,
            radius: float,
            std_grav_param: float,
            mass: float,
            sma: float,
            apoapsis: float,
            periapsis: float
        ):

        """
        Initializes a Planet object.

        :param name: The name of the celestial body.
        :param parent: The name of its parent body. None if the body has no parent (e.g. Kerbol).
        :param radius: The radius of the celestial body in meters.
        :param std_grav_param: The standard gravitational parameter (μ) in m^3/s^2.
        :param mass: The mass of the celestial body in kilograms.
        :param sma: The semi-major axis of the celestial body's orbit around its parent body in meters.
        :param apoapsis: The apoapsis of the celestial body's orbit around its parent body in meters.
        :param periapsis: The periapsis of the celestial body's orbit around its parent body in meters.
        """

        self.name = name
        self.parent = parent
        self.radius = radius
        self.std_grav_param = std_grav_param
        self.mass = mass
        self.sma = sma
        self.apoapsis = apoapsis
        self.periapsis = periapsis