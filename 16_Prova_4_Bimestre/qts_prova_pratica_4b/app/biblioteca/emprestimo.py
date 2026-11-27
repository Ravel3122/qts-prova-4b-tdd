limite_atraso_leve = 7
valor_dia_atraso_leve = 1.50
valor_dia_atraso_prolongado = 3.00
taxa_administrativa = 5.00
teto_multa = 60.00
fator_pagamento_perfil = {"aluno": 1.0, "funcionario": 0.80, "professor": 0.50}

def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    if dias_atraso <= 0:
        return 0.0

    if dias_atraso <= limite_atraso_leve:
        multa = dias_atraso * valor_dia_atraso_leve
    else:
        multa = dias_atraso * valor_dia_atraso_prolongado + taxa_administrativa

    fator = fator_pagamento_perfil.get(perfil_leitor.strip().lower(), 1.0)    
    return min (multa * fator, teto_multa)