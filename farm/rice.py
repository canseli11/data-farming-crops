"""Module: rice - pirinç ekini."""

from farm.crop import Crop


class Rice(Crop):
    """Pirinç: sulamada 5, transplant ile 10 grain üretir."""

    def water(self):
        """Pirinci sular ve 5 grain ekler."""
        self.grains += 5

    def transplant(self):
        """Pirinci başka yere diker ve 10 grain ekler."""
        self.grains += 10
