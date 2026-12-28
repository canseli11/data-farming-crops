"""Module: crop - ortak ekin davranışlarını içeren parent class."""
# pylint: disable=too-few-public-methods


class Crop:
    """Çiftlikteki tüm ekinlerin ortak özellikleri."""

    def __init__(self):
        self.grains = 0

    def ripe(self):
        """Ekin en az 15 grain ürettiyse True döner."""
        return self.grains >= 15
