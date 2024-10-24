# This is the Python script for your project

# def obtem_dimensao(n):
#     """
#     FAZER DOCSTRINGS
#     """
#     return (chr(96+n*2), n*2)

#TAD posicao
def cria_posicao(col, lin):
    """Recebe um caracter e um inteiro correspondentes à coluna e linha da posição e devolve a posição correspondente formatada.
    O construtor verifica a validade dos argumentos e gera uma exceção _ValueError_ se não o forem.
    Parameters:
        col (str): Letra da coluna
        lin (int): Número da coluna
    Returns:
        position: A representação da posição é um tuplo (coluna, linha), em  que a letra é convertida para um número"""
    #A posição é caracterizada como um tuplo: é imutável e hashable
    if not (type(col)==str and type(lin)==int):
        raise ValueError('cria_posicao: argumentos invalidos')
    if not (len(col)==1 and ord(col) in tuple(range(97, 107)) and 1<=lin<=10):
        raise ValueError('cria_posicao: argumentos invalidos')
    return (ord(col)-96, lin)

def obtem_pos_col(pos):
    """Receve uma posição e devolve a respetiva letra coluna.
    Parameters:
        pos (position): Posição
    Returns:
        str: Número da coluna"""
    return chr(pos[0]+96)

def obtem_pos_lin(pos):
    """Receve uma posição e devolve o respetivo número da linha.
    Parameters:
        pos (position): Posição
    Returns:
        int: Número da linha"""
    return pos[1]

def eh_posicao(arg):
    """Verifica se o argumento é um TAD posição, retornando `True` se for ou `False` se não.
    Parameters:
        pos (position): Posição
    Returns:
        bool: `True` se for uma posição ou `False` se não for"""
    if type(arg)==tuple and len(arg)==2:
        if type(arg[0])==type(arg[1])==int:
            if 1<=ord(obtem_pos_col(arg))-96<=10 and 1<=obtem_pos_lin(arg)<=10:
                return True
            else:
                return False
        else:
            return False
    else:
        return False

def posicoes_iguais(p1, p2):
    """Verifica se `p1`` e `p2`` são posições e iguais, retornando `True` se sim ou `False` se não.
    Parameters:
        p1 (position): Posição a testar
        p2 (position): Posição a testar
    Returns:
        bool: `True` se forem iguais ou `False` se não forem"""
    return eh_posicao(p1) and eh_posicao(p2) and p1==p2

def posicao_para_str(p):
    """Recebe uma posição e retorna a cadeia de caracteres 
    Parameters:
        p (position): Posição de entrada
    Returns:
        str: Cadeia de caracteres do valor correspondente à posição (ex: `a2`, `c5`)"""
    return str(obtem_pos_col(p))+str(obtem_pos_lin(p))

def str_para_posicao(s):
    """Recebe uma cadeia de caracteres correspondente a uma posição e retorna a posição no formato do _TAD_
    Parameters:
        s (str): Cadeia de carracteres correspondente a uma posição
    Returns:
        position: Posição no formato do _TAD_"""
    return cria_posicao(s[0], int(s[1:]))

def eh_posicao_valida(pos, n):
    """Recebe uma posição e um valor de _n_ e retorna `True` se a posição for válida para o tabuleiro com _n_ órbitas ou `False` se não for válida.
    Parameters:
        pos (position): Posição a ser verificada
        n (int): Nº de órbitas do tabuleiro
    Returns:
        boolean: `True` se _pos_ for válida ou `False` se não for"""
    if not (eh_posicao(pos)):
        return False
    return 0<ord(obtem_pos_col(pos))-96<=n*2 and 0<obtem_pos_lin(pos)<=n*2 and 2<=n<=5

def obtem_posicoes_adjacentes(pos, n, diag):
    """Recebe uma posição e um valor de n-órbitas do tabuleiro e retorna um tuplo com as posições do tabuleiro adjacentes à posição.
    Recebe também o indicador `ort` qe identifica se são todas as posições adjacentes ou só as ortogonais"""
    #  8   1   2
    #  7  pos  3
    #  6   5   4 
    adj=((pos[0],  pos[1]-1),
         (pos[0]+1,pos[1]-1),
         (pos[0]+1,pos[1]),
         (pos[0]+1,pos[1]+1),
         (pos[0],  pos[1]+1),
         (pos[0]-1,pos[1]+1),
         (pos[0]-1,pos[1]),
         (pos[0]-1,pos[1]-1))  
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
            if eh_posicao(adj[i]) and i%2==0:
                if eh_posicao_valida(adj[i], n):
                    outTupl += (adj[i], )
    return outTupl

def ordena_posicoes(tup, n):
    """FAZER DOCSTRINGS"""
    outTup=()
    #Usa distância de Chebyshev, mas vai ter números com vírgula -> flutuantes
    poscentral = ((1+2*n)/2, (1+2*n)/2)
    for dist in [x/10 for x in range(5, 5+10*n, 10)]: #Distâncias: 0.5, 1.5, 2.5, 3.5, 4.5
        #dist corresponde à distância a ser verificada, começando pela mais pequena até à maior possível
        #este método vai já deixar as posições ordenadas por distância, depois por ordem de posição
        for linh in range(1, n*2+1): #Linhas
            for coln in range(1, n*2+1): #Colunas: no formato int
                if max(abs(coln-poscentral[0]), abs(linh-poscentral[1]))==dist and cria_posicao(chr(coln+96), linh) in tup:
                    #O coln e linh vai passar por todas as posições do tabuleiro
                    #Se houver uma posição que tenha a posição a verificar, e que esteja no tuplo, é para adicionar ao tuplo de saída
                    outTup += (cria_posicao(chr(coln+96),linh),)
    return outTup

#TAD Pedra
#A representação da pedra é um tuplo com uma string: X para preta, O para branca ou ' ' para neutra
def cria_pedra_branca():
    """FAZER DOCSTRINGS"""
    return -1

def cria_pedra_preta():
    """FAZER DOCSTRINGS"""
    return 1

def cria_pedra_neutra():
    """FAZER DOCSTRINGS"""
    return 0

def eh_pedra(arg):
    """FAZER DOCSTRINGS"""
    return type(arg)==int and arg in (cria_pedra_branca(), cria_pedra_preta(), cria_pedra_neutra())

def eh_pedra_branca(ped):
    """FAZER DOCSTRINGS"""
    return ped==cria_pedra_branca()

def eh_pedra_preta(ped):
    """FAZER DOCSTRINGS"""
    return ped[0]==cria_pedra_preta()

def pedras_iguais(ped1, ped2):
    """FAZER DOCSTRINGS"""
    return eh_pedra(ped1) and eh_pedra(ped2) and ped1==ped2

def pedra_para_str(ped):
    """FAZER DOCSTRINGS"""
    if ped==cria_pedra_branca():
        return 'O'
    elif ped==cria_pedra_preta():
        return 'X'
    else:
        return ' '
    
def eh_pedra_jogador(ped):
    """FAZER DOCSTRINGS"""
    return ped!=cria_pedra_neutra()

def pedra_para_int(ped):
    """FAZER DOCSTRINGS"""
    return ped

#TAD Tabuleiro
def cria_tabuleiro_vazio(n):
    """FAZER DOCSTRINGS"""
    if type(n)!=int:
        return ValueError('cria_tabuleiro_vazio: argumento invalido')
    if not (2<=n<=5):
        return ValueError('cria_tabuleiro_vazio: argumento invalido')
    tab={}
    for linh in range(1,2*n+1):
        for coln in range(1,2*n+1):
            tab[cria_posicao(chr(coln+96), linh)]=cria_pedra_neutra()
    return tab

def cria_tabuleiro(n, tPreto, tBranco):
    if not (type(n)==int and type(tPreto)==tuple and type(tBranco)==tuple):
        return ValueError('cria_tabuleiro: argumentos invalidos')
    if not (2<=n<=5):
        return ValueError('cria_tabuleiro: argumentos invalidos')
    tab = cria_tabuleiro_vazio(n)
    if type(n)!=int or 
    for i in tPreto:
