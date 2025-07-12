import numpy as np

class BlurData:
    noise_list = ['motion_blur', 'focus_blur']

    def __init__(self, types: str, values: list):
        """
        Initializes the BlurData instance with a specified blur type and corresponding values.

        Args:
            types: The blur type, must be one of 'motion_blur' or 'focus_blur'.
            values: A list of parameters for the specified blur type.
        """
        self.__types = types
        self.__values = values

    # Getter for typology
    @property
    def typology(self):
        """Returns the blur type."""
        return self.__types

    # Setter for typology
    @typology.setter
    def typology(self, t: str):
        """Sets the blur type, ensuring it's valid."""
        t = t.lower()
        if t not in self.noise_list:
            raise ValueError(f"Typology must be one of {self.noise_list}")
        self.__types = t

    # Getter for values
    @property
    def values(self):
        """Returns the parameters for the blur type."""
        return self.__values

    # Setter for values
    @values.setter
    def values(self, values: list):
        """
        Sets the parameters for the blur type, with validation specific to each type.
        """
        if not isinstance(values, list):
            raise TypeError("Values must be a list.")

        if self.__types == 'motion_blur':
            if len(values) != 2:
                raise ValueError("Motion blur requires values = [ksize, angle].")
            if not (isinstance(values[0], int) and isinstance(values[1], float)):
                raise ValueError("Motion blur values must be [int, float].")
            if not (-360.0 <= values[1] <= 360.0):
                raise ValueError("Angle must be between -360.0° and 360.0°.")
        elif self.__types == 'focus_blur':
            if len(values) != 2:
                raise ValueError("Focus blur requires values = [blur_kernel, sigma].")
            if not isinstance(values[0], tuple):
                raise ValueError("Blur kernel must be a tuple.")
            if len(values[0]) != 2:
                raise ValueError("Blur kernel must be a 2-element tuple.")
            if not (isinstance(values[0][0], int) and isinstance(values[0][1], int)):
                raise ValueError("Blur kernel must contain two integers.")
            if values[0][0] % 2 == 0 or values[0][1] % 2 == 0:
                raise ValueError("Blur kernel must contain two odd integers.")
            if not isinstance(values[1], float):
                raise ValueError("Sigma must be a float.")
        else:
            raise ValueError(f"Unsupported blur type: {self.__types}")

        self.__values = values