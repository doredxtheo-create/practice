# Parent Class(Mother) Wirh The Method Cook, Bringing "Mom Is Cooking Healthy Food." CHild Class(Jeehaan) With Its Own Cook method which brings"Son Is Ordering Pizza Again" And Use super() to Call The Parent Class Method Book. 

class Mother:
    def cook(self):
        print("Mother Is Cooking Healthy Food.")
        
class Jihaan(Mother):
    def cook(self):
        super().cook()
        print("My Dumb Son Is Ordering Pizza Again When i am making healthy food!")
        
        
        