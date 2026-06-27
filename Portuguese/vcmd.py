def somente_numeros_altura(texto):
    """Valida se a string `texto` é um número aceitável para o Entry.
    Regras:
    - aceita string vazia (permite apagar o campo)
    - permite somente dígitos e no máximo uma vírgula (para separador decimal)
    - não permite começar com vírgula
    - limita o comprimento a 3 caracteres (para evitar entradas excessivamente longas)
    """
    if texto == '':
        return True
    if texto.count(',') > 1:
        return False
    if texto[0] == ',':
        return False
    if len(texto) > 3:
        return False
    if all(c in '0123456789,' for c in texto):
        return True
    return False

def somente_numeros_peso(texto):
    """Valida se a string `texto` é um número aceitável para o Entry.
    Regras:
    - aceita string vazia (permite apagar o campo)
    - permite somente dígitos e no máximo uma vírgula (para separador decimal)
    - não permite começar com vírgula
    - limita o comprimento a 5 caracteres (para evitar entradas excessivamente longas)
    """
    if texto == '':
        return True
    if texto.count(',') > 1:
        return False
    if texto[0] == ',':
        return False
    if len(texto) > 5:
        return False
    if all(c in '0123456789,' for c in texto):
        return True
    return False