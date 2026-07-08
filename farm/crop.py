class Crop:
    """Tüm ekinlerin ortak atası (Parent sınıf)"""
    def __init__(self):
        # Tüm ekinler 0 tane (grain) ile başlar
        self.grains = 0

    def ripe(self):
        # Tüm ekinler 15'e ulaşınca olgunlaşır
        if self.grains >= 15:
            return True
        else:
            return False
