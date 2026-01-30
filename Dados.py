class Dados():
    def coletar(self):
        print("-" * 50)
        self.capital = float(input("Capital (R$): "))
        self.taxa = float(input("Taxa (%): ")) / 100
        self.tempo = int(input("Tempo (meses): "))
        print("-" * 50)
        return self
        

    
        
        