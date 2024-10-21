# This is the Python script for your project

def valueerror(func):
    """
    """
    raise ValueError(f'{func}: argumentos invalidos')

#TAD posicao
def cria_posicao(col, lin):
    """
    Recebe um caracter e um inteiro correspondentes à coluna e linha da posição e devolve a posição correspondente formatada.
    O construtor verifica a validade dos argumentos e gera uma exceção _ValueError_ se não o forem.

    Parameters:
        col (str): Letra da coluna
        lin (int): Número da coluna

    Returns:
        str: Conjunto da coluna e linha (ex: ``a2``, ``e4``)
    """
    #A posição é caracterizada como um tuplo: é imutável e hashable
    if not (type(col)==str and type(lin)==int):
        valueerror('cria_posicao')
        #raise ValueError('cria_posicao: argumentos invalidos')
    if not (len(col)==1 and col in ('a','b','c','d','e','f','g','h','i','j') and 1<=lin<=10):
        valueerror('cria_posicao')
        #raise ValueError('cria_posicao: argumentos invalidos')
    return (str(col)+str(lin))


def obtem_pos_col(pos):
    """
    Receve uma posição e devolve a respetiva coluna.

    Parameters:
        pos (position): Posição

    Returns:
        str: Letra da coluna
    """
    return pos[0]


def obtem_pos_lin(pos):
    """
    Receve uma posição e devolve a respetiva linha.

    Parameters:
        pos (position): Posição

    Returns:
        int: Número da linha
    """
    return int(pos[1:])


def eh_posicao(arg):
    """
    Verifica se o argumento é um TAD posição, retornando `True` se for ou `False` se não.

    Parameters:
        pos (position): Posição

    Returns:
        bool: `True` se for uma posição ou `False` se não for
    """
    if type(arg)==str and len(arg) in (2, 3): #pode ter 2 (ex: b3) ou 3 (ex: a10)
        if not (type(obtem_pos_col(arg))==str and type(obtem_pos_lin(arg))==int):
            return False
        if not (obtem_pos_col(arg) in ('a','b','c','d','e','f','g','h','i','j') and 1<=obtem_pos_lin(arg)<=10):
            return False
        return True
    else:
        return False


def posicoes_iguais(p1, p2):
    """
    Verifica se `p1`` e `p2`` são posições e iguais, retornando `True` se sim ou `False` se não.

    Parameters:
        p1 (position): Posição a testar
        p2 (position): Posição a testar

    Returns:
        bool: `True` se forem iguais ou `False` se não forem
    """
    return eh_posicao(p1) and eh_posicao(p2) and p1==p2


def posicao_para_str(p):
    """
    Recebe uma posição e retorna a cadeia de caracteres 

    Parameters:
        p (position): Posição de entrada

    Returns:
        str: Cadeia de caracteres do valor correspondente à posição (ex: `a2`, `c5`)
    """
    return p


def str_para_posicao(s):
    """
    Recebe uma cadeia de caracteres correspondente a uma posição e retorna a posição no formato do _TAD_

    Parameters:
        s (str): Cadeia de carracteres correspondente a uma posição

    Returns:
        position: Posição no formato do _TAD_
    """
    return cria_posicao(obtem_pos_col(s), obtem_pos_lin(s))


def eh_posicao_valida(pos, n):
    """
    Recebe uma posição e um valor de _n_ e retorna `True` se a posição for válida para o tabuleiro com _n_ órbitas ou `False` se não for válida.

    Parameters:
        pos (position): Posição a ser verificada
        n (int): Nº de órbitas do tabuleiro
    Returns:
        boolean: `True` se _pos_ for válida ou `False` se não for
    """
    if not (eh_posicao(pos)):
        valueerror(eh_posicao_valida)
    return ord(obtem_pos_col(pos))<=n*2+96 and obtem_pos_lin(pos)<=n*2 and 2>=n>=5


def obtem_posicoes_adjacentes(pos, n, diag):
    """
    Recebe uma posição e um valor de n-órbitas do tabuleiro e retorna um tuplo com as posições do tabuleiro adjacentes à posição.
    Recebe também o indicador `ort` qe identifica se são todas as posições adjacentes ou só as ortogonais
    """
    adj=()
    if obtem_pos_col(posicao_para_str(pos))!='a' and obtem_pos_lin(posicao_para_str(pos))!=1:
        #Existe alguma posição no canto superior esquerdo
        adj+=(cria_posicao(chr(ord(obtem_pos_col(pos))-1), obtem_pos_lin(pos)-1), )

    if obtem_pos_col(posicao_para_str(pos))!='a' and diag:
        #Existe alguma posição acima (requer parâmetro diagonal como True)
        adj+=(cria_posicao(obtem_pos_col(pos), obtem_pos_lin(pos)-1), )
    
    if obtem_pos_col(posicao_para_str(pos))!='a' and obtem_pos_lin(posicao_para_str(pos))!=:
        #Existe alguma posição no canto superior esquerdo
        adj+=(cria_posicao(chr(ord(obtem_pos_col(pos))-1), obtem_pos_lin(pos)-1), )