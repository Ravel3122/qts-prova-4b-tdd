limite_atraso_leve = 7
valor_dia_atraso_leve = 1.50
valor_dia_atraso_prolongado = 3.00
taxa_administrativa = 5.00

def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    if dias_atraso <= 0:
        return 0.0
    if dias_atraso <= limite_atraso_leve:
        return dias_atraso * valor_dia_atraso_leve
    return dias_atraso * valor_dia_atraso_prolongado + taxa_administrativa