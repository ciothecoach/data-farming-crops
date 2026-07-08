from farm.crop import Crop

# Rice, Crop sınıfından miras alıyor
class Rice(Crop):
    
    # Sadece pirince ÖZEL olan su miktarını yazıyoruz
    def water(self):
        self.grains += 5

    # Sadece pirince ÖZEL olan transplant (şaşırtma) metodunu bırakıyoruz
    def transplant(self):
        self.grains += 10