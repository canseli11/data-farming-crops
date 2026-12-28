"""Module: corn - mısır ekini."""
# pylint: disable=too-few-public-methods

from farm.crop import Crop


class Corn(Crop):
    """Mısır: her sulamada 10 grain üretir."""

    def water(self):
        """Mısırı sular ve 10 grain ekler."""
        self.grains += 10
