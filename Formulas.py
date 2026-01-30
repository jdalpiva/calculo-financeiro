

class Formulas:
    def __init__(self, dados):
        self.d = dados
    
    def montante_composto(self):
        # Retorna o montante total (capital + juros)
        montante = self.d.capital * (1 + self.d.taxa) ** self.d.tempo
        return montante
    
    def juros_composto(self):
         # Retorno apenas juros (rendimento)
        montante = self.montante_composto() 
        juros = montante - self.d.capital
        return juros
    
    def mostrar_composto(self):
        # Mostrar calculo completo formatado 
        montante = self.montante_composto()
        juros = self.juros_composto()
        
        resultado = f"""
        
# Juros Compostos
{'='*30}
Capital Inicial: R$ {self.d.capital:.2f}
Taxa: {self.d.taxa*100:.2f}% ao periodo
Tempo: {self.d.tempo} periodos 
Fórmula: M = C * (1+i)^n

Juros: R$ {juros:.2f}
Montante: R$ {montante:.2f}
{'='*30}
"""
        return resultado
    
       # Juros SImples
       
    def montante_simples(self):
        # Montante simples: M = C * (1 + i * n)
        montante = self.d.capital * (1 + self.d.taxa * self.d.tempo)
        return montante 
    
    def juros_simples(self):
        # Juros simples J = C * i * n
        juros = self.d.capital * self.d.taxa * self.d.tempo
        return juros
    
        