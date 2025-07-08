class NoiseData:

    def __init__(self, typology: str, values: list):
        self.typology = typology
        self.values = values

    # Getter
    @property
    def typology(self):
        return self._type

    # Setter
    @typology.setter
    def typology(self, t: str):
        t = t.lower()
        if t not in ("gaussian", "salt_pepper"):
            raise ValueError("typology deve essere 'gaussian' o 'salt_pepper'")
        self._type = t

    # Getter
    @property
    def values(self):
        return self._values

    # Setter
    @values.setter
    def values(self, values: list):
        if not isinstance(values, list):
            raise TypeError("values deve essere una lista")
        if self._type == "gaussian":
            if len(values) != 1 or not isinstance(values[0], (int, float)):
                raise ValueError("Per gaussian, values deve essere [std_dev]")
        elif self._type == "salt and pepper":
            if len(values) != 1 or not (0 <= values[0] <= 1):
                raise ValueError("Per salt_pepper, values deve essere [amount] tra 0 e 1")
        self._values = values

