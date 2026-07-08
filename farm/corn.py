# Ortak atayı (Crop) içeri aktarıyoruz
from farm.crop import Crop

# Corn, Crop sınıfından miras alıyor
class Corn(Crop):
    # __init__ ve ripe metotlarını sildik, çünkü onları babasından (Crop) alacak.
    
    # Sadece mısıra ÖZEL olan özelliği bırakıyoruz:
    def water(self):
        self.grains += 10

