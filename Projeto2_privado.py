# This is the Python script for your project

#TAD posicao
def cria_posicao(col, lin):
    """
    FAZER DOCSTRINGS
    """
    if not (type(col)==str and type(lin)==int):
        raise ValueError('cria_posicao: argumentos invalidos')
    if not (len(col)==1 and col in ('a','b','c','d','e','f','g','h','i','j') and 1<=lin<=10):
        raise ValueError('cria_posicao: argumentos invalidos')
    return str(col)+str(lin)

def obtem_pos_col(pos):
    """
    FAZER DOCSTRINGS
    """
    return pos[0]

def obtem_pos_lin(pos):
    """
    FAZER DOCSTRINGS
    """
    return pos[1:]

def eh_posicao(arg):
    """
    FAZER DOCSTRINGS
    """
    if len(arg) in (2, 3): #pode ter 2 (ex: b3) ou 3 (ex: a10)
        if not (type(obtem_pos_col(arg))==str and type(obtem_pos_lin(arg))==int):
            return False
        if not (obtem_pos_col(arg) in ('a','b','c','d','e','f','g','h','i','j') and 1<=obtem_pos_col(arg)<=10):
            return False
        return True
    else:
        return False
    
def posicoes_iguais(p1, p2):
    """
    FAZER DOCSTRINGS
    """
    return eh_posicao(p1) and eh_posicao(p2) and p1==p2

def posicao_para_str(p):
    """
    FAZER DOCSTRINGS
    """
    return p

def str_para_posicao(s):
    """
    FAZER DOCSTRINGS
    """
    return s