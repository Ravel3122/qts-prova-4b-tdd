limite_atraso_leve = 7
valor_dia_atraso_leve = 1.50
valor_dia_atraso_prolongado = 3.00
taxa_administrativa = 5.00

def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    if dias_atraso <= 0:
        return 0.0

    if dias_atraso <= 7:
        multa = dias_atraso * 1.50
    else:
        multa = dias_atraso * 3.00 + 5.00

    perfil = perfil_leitor.strip().lower()
    if perfil == "professor":
        multa *= 0.50
    elif perfil == "funcionario":
        multa *= 0.80
        
    return min (multa, 60.00)