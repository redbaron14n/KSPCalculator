class Planet:

    """
    A class representing celestial bodies (including non-planets) in KSP.
    """

    def __init__(
            self,
            name: str,
            radius: float,
            std_grav_param: float,
            mass: float,
            parent: str | None = None,
            sma: float | None = None,
            apoapsis: float | None = None,
            periapsis: float | None = None
        ):

        """
        Initializes a Planet object.

        :param name: The name of the celestial body.
        :param radius: The radius of the celestial body in meters.
        :param std_grav_param: The standard gravitational parameter (μ) in m^3/s^2.
        :param mass: The mass of the celestial body in kilograms.
        :param parent: The name of its parent body. None if the body has no parent (e.g. Kerbol).
        :param sma: The semi-major axis of the celestial body's orbit around its parent body in meters. None if the body has no parent.
        :param apoapsis: The apoapsis of the celestial body's orbit around its parent body in meters. None if the body has no parent.
        :param periapsis: The periapsis of the celestial body's orbit around its parent body in meters. None if the body has no parent.
        """

        self.name = name
        self.parent = parent
        self.radius = radius
        self.std_grav_param = std_grav_param
        self.mass = mass
        self.sma = sma
        self.apoapsis = apoapsis
        self.periapsis = periapsis

    
    ########################################
    # Getters and Setters
    ########################################


    @property
    def name(self) -> str:

        return self._name
    

    @name.setter
    def name(self, value: str):

        self._name = value


    @property
    def radius(self) -> float:

        return self._radius


    @radius.setter
    def radius(self, value: float):

        if value <= 0:
            raise ValueError("Radius must be a positive value.")
        self._radius = value


    @property
    def std_grav_param(self) -> float:

        return self._std_grav_param


    @std_grav_param.setter
    def std_grav_param(self, value: float):

        if value <= 0:
            raise ValueError("Standard gravitational parameter must be a positive value.")
        self._std_grav_param = value


    @property
    def mass(self) -> float:

        return self._mass


    @mass.setter
    def mass(self, value: float):

        if value <= 0:
            raise ValueError("Mass must be a positive value.")
        self._mass = value


    @property
    def parent(self) -> str | None:

        return self._parent


    @parent.setter
    def parent(self, value: str | None):

        self._parent = value


    @property
    def sma(self) -> float | None:

        return self._sma


    @sma.setter
    def sma(self, value: float | None):

        if self._parent is None and value is not None:
            raise ValueError("SMA can only be set if the body has a parent.")
        if self._parent is not None and value is None:
            raise ValueError("SMA cannot be set to None if the body has a parent.")
        if value is not None and value <= 0:
            raise ValueError("SMA must be a positive value.")
        self._sma = value


    @property
    def apoapsis(self) -> float | None:

        return self._apoapsis


    @apoapsis.setter
    def apoapsis(self, value: float | None):

        if self._parent is None and value is not None:
            raise ValueError("Apoapsis can only be set if the body has a parent.")
        if self._parent is not None and value is None:
            raise ValueError("Apoapsis cannot be set to None if the body has a parent.")
        if value is not None and value <= 0:
            raise ValueError("Apoapsis must be a positive value.")
        self._apoapsis = value


    @property
    def periapsis(self) -> float | None:

        return self._periapsis


    @periapsis.setter
    def periapsis(self, value: float | None):

        if self._parent is None and value is not None:
            raise ValueError("Periapsis can only be set if the body has a parent.")
        if self._parent is not None and value is None:
            raise ValueError("Periapsis cannot be set to None if the body has a parent.")
        if value is None:
            self._periapsis = None
        elif value <= 0:
            raise ValueError("Periapsis must be a positive value.")
        elif self._apoapsis is None:
            raise ValueError("Apoapsis must be set before setting periapsis.")
        elif value > self._apoapsis:
            raise ValueError("Periapsis must be less than or equal to apoapsis.")
        else:
            self._periapsis = value