# This is the Python script for your project

def valueerror(func):
    """
    FAZER DOCSTRINGS
    """
    raise ValueError(f'{func}: argumentos invalidos')

# def obtem_dimensao(n):
#     """
#     FAZER DOCSTRINGS
#     """
#     return (chr(96+n*2), n*2)

#TAD posicao
def cria_posicao(col, lin):
    """
    Recebe um caracter e um inteiro correspondentes à coluna e linha da posição e devolve a posição correspondente formatada.
    O construtor verifica a validade dos argumentos e gera uma exceção _ValueError_ se não o forem.
    Parameters:
        col (str): Letra da coluna
        lin (int): Número da coluna
    Returns:
        position: A representação da posição é um tuplo (coluna, linha), em  que a letra é convertida para um número
    """
    #A posição é caracterizada como um tuplo: é imutável e hashable
    if not (type(col)==str and type(lin)==int):
        valueerror('cria_posicao')
        #raise ValueError('cria_posicao: argumentos invalidos')
    if not (len(col)==1 and ord(col) in tuple(range(97, 107)) and 1<=lin<=10):
        valueerror('cria_posicao')
        #raise ValueError('cria_posicao: argumentos invalidos')
    return (ord(col)-96, lin)

def obtem_pos_col(pos):
    """
    Receve uma posição e devolve a respetiva coluna no formato da posição, ou seja, sem representação.
    Parameters:
        pos (position): Posição
    Returns:
        int: Número da coluna
    """
    return pos[0]

def obtem_pos_lin(pos):
    """
    Receve uma posição e devolve a respetiva linha no formato da posição, ou seja, sem representação.
    Parameters:
        pos (position): Posição
    Returns:
        int: Número da linha
    """
    return pos[1]

def eh_posicao(arg):
    """
    Verifica se o argumento é um TAD posição, retornando `True` se for ou `False` se não.
    Parameters:
        pos (position): Posição
    Returns:
        bool: `True` se for uma posição ou `False` se não for
    """
    if type(arg)==tuple and len(arg)==2:
        if type(arg[0])==type(arg[1])==int:
            if 1<=obtem_pos_col(arg)<=10 and 1<=obtem_pos_lin(arg)<=10:
                return True
            else:
                return False
        else:
            return False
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
    return str(chr(obtem_pos_col(p)+96))+str(obtem_pos_lin(p))

def str_para_posicao(s):
    """
    Recebe uma cadeia de caracteres correspondente a uma posição e retorna a posição no formato do _TAD_
    Parameters:
        s (str): Cadeia de carracteres correspondente a uma posição
    Returns:
        position: Posição no formato do _TAD_
    """
    return cria_posicao(s[0], int(s[1:]))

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
    return 0<obtem_pos_col(pos)<=n*2 and 0<obtem_pos_lin(pos)<=n*2 and 2<=n<=5

def obtem_posicoes_adjacentes(pos, n, diag):
    """
    Recebe uma posição e um valor de n-órbitas do tabuleiro e retorna um tuplo com as posições do tabuleiro adjacentes à posição.
    Recebe também o indicador `ort` qe identifica se são todas as posições adjacentes ou só as ortogonais

    PROCURAR MELHOR MÉTODO
    """
    #  1   2   3
    #  8  pos  4
    #  7   6   5
    adj=(((obtem_pos_col(pos))-1,obtem_pos_lin(pos)-1), 
         ((obtem_pos_col(pos)),  obtem_pos_lin(pos)-1), 
         ((obtem_pos_col(pos))+1,obtem_pos_lin(pos)-1),
         ((obtem_pos_col(pos))+1,obtem_pos_lin(pos)), 
         ((obtem_pos_col(pos))+1,obtem_pos_lin(pos)+1), 
         ((obtem_pos_col(pos)),  obtem_pos_lin(pos)+1), 
         ((obtem_pos_col(pos))-1,obtem_pos_lin(pos)+1), 
         ((obtem_pos_col(pos))-1,obtem_pos_lin(pos)))
    
    outTupl=()
    if diag==True:
        #Incuir diagonais
        for i in adj:
            if eh_posicao(i):
                if eh_posicao_valida(i, n):
                    outTupl += (i, )
    elif diag==False:
        #Só ortogonais
        #Como as diagonais no tuplo acima estão alternadas e os respetivos índices são pares, pode ser filtrado por uma verificação se o índice é par ou não
        for i in range(0, len(adj)):
            if eh_posicao(adj[i]) and i%2!=0:
                if eh_posicao_valida(adj[i], n):
                    outTupl += (adj[i], )
    # if eh_posicao_valida(str(chr(ord(obtem_pos_col(pos))-1))+str(obtem_pos_lin(pos)-1), n) and diag:
    #     #1 - Existe alguma posição no canto superior esquerdo (requer parâmetro diagonal como True)
    #     adj+=(cria_posicao(chr(ord(obtem_pos_col(pos))-1), obtem_pos_lin(pos)-1), )
    # if eh_posicao_valida(str(obtem_pos_col(pos))+str(obtem_pos_lin(pos)-1), n):
    #     #2 - Existe alguma posição acima
    #     adj+=(cria_posicao(obtem_pos_col(pos), obtem_pos_lin(pos)-1), )
    # if eh_posicao_valida(str(chr(ord(obtem_pos_col(pos))+1))+str(obtem_pos_lin(pos)-1), n) and diag:
    #     #3 - Existe alguma posição no canto superior direito (requer parâmetro diagonal como True)
    #     adj+=(cria_posicao(chr(ord(obtem_pos_col(pos))+1), obtem_pos_lin(pos)-1), )
    # if eh_posicao_valida(str(chr(ord(obtem_pos_col(pos))+1))+str(obtem_pos_lin(pos)), n):
    #     #4 - Existe alguma posição à direita
    #     adj+=(cria_posicao(chr(ord(obtem_pos_col(pos))+1), obtem_pos_lin(pos)), )
    # if eh_posicao_valida(cria_posicao(chr(ord(obtem_pos_col(pos))+1), obtem_pos_lin(pos)+1), n) and diag:
    #     #5 - Existe alguma posição no canto inferior direito (requer parâmetro diagonal como True)
    #     adj+=(cria_posicao(chr(ord(obtem_pos_col(pos))+1), obtem_pos_lin(pos)+1), )
    # if eh_posicao_valida(cria_posicao(obtem_pos_col(pos), obtem_pos_lin(pos)+1), n):
    #     #6 - Existe alguma posição abaixo
    #     adj+=(cria_posicao(obtem_pos_col(pos), obtem_pos_lin(pos)+1), )
    # if eh_posicao_valida(cria_posicao(chr(ord(obtem_pos_col(pos))-1), obtem_pos_lin(pos)+1), n) and diag:
    #     #7 - Existe alguma posição no canto inferior esquerdo (requer parâmetro diagonal como True)
    #     adj+=(cria_posicao(chr(ord(obtem_pos_col(pos))-1), obtem_pos_lin(pos)+1), )
    # if eh_posicao_valida(cria_posicao(chr(ord(obtem_pos_col(pos))-1), obtem_pos_lin(pos)), n):
    #     #8 - Existe alguma posição à esquerda
    #     adj+=(cria_posicao(chr(ord(obtem_pos_col(pos))-1), obtem_pos_lin(pos)), )
    return outTupl

def ordena_posicoes(tup, n):
    outTup=()
    #Usa distância de Chebyshev, mas vai ter números com vírgula -> flutuantes
    poscentral = ((1+2*n)/2, (1+2*n)/2)
    for dist in [x/10 for x in range(5, 5+10*n, 10)]: #Distâncias: 0.5, 1.5, 2.5, 3.5, 4.5
        #dist corresponde à distância a ser verificada, começando pela mais pequena até à maior possível
        #este método vai já deixar as posições ordenadas por distância, depois por ordem de posição
        for linh in range(1, n+1): #Linhas
            for coln in range(1, n+1): #Colunas: no formato int
                if max(abs(coln-poscentral[0]), abs(linh-poscentral[1]))==dist and cria_posicao(chr(coln+96), linh) in tup:
                    #O coln e linh vai passar por todas as posições do tabuleiro
                    #Se houver uma posição que tenha a posição a verificar, e que esteja no tuplo, é para adicionar ao tuplo de saída
                    outTup += (cria_posicao(chr(coln+96),linh),)

    return outTup

tup = (cria_posicao('a',1), cria_posicao('a',3), cria_posicao('b',1), cria_posicao('b',2))
print(tuple(posicao_para_str(i) for i in ordena_posicoes(tup, 2)))