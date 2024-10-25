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
    """Recebe uma posição e devolve a respetiva letra da coluna.
    Parameters:
        pos (position): Posição
    Returns:
        str: Número da coluna"""
    return chr(pos[0]+96)

def obtem_pos_col_int(pos):
    """Mesmo funcionamento de `obtem_pos_col`, mas retorna o valor da implementação do TAD posição, que é um inteiro
    Parameters:
        pos (position): Posição
    Returns:
        int: Número da coluna"""
    return pos[0]


def obtem_pos_lin(pos):
    """Recebe uma posição e devolve o respetivo número da linha.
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
            if 1<=obtem_pos_col_int(arg)<=10 and 1<=obtem_pos_lin(arg)<=10:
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
    return 0<obtem_pos_col_int(pos)<=n*2 and 0<obtem_pos_lin(pos)<=n*2 and 2<=n<=5

def obtem_posicoes_adjacentes(pos, n, diag):
    """Recebe uma posição e um valor de n-órbitas do tabuleiro e retorna um tuplo com as posições do tabuleiro adjacentes à posição.
    Recebe também o indicador `ort` que identifica se são todas as posições adjacentes ou só as ortogonais"""
    #  8   1   2
    #  7  pos  3
    #  6   5   4 
    adj=((obtem_pos_col_int(pos),  obtem_pos_lin(pos)-1),
         (obtem_pos_col_int(pos)+1,obtem_pos_lin(pos)-1),
         (obtem_pos_col_int(pos)+1,obtem_pos_lin(pos)),
         (obtem_pos_col_int(pos)+1,obtem_pos_lin(pos)+1),
         (obtem_pos_col_int(pos),  obtem_pos_lin(pos)+1),
         (obtem_pos_col_int(pos)-1,obtem_pos_lin(pos)+1),
         (obtem_pos_col_int(pos)-1,obtem_pos_lin(pos)),
         (obtem_pos_col_int(pos)-1,obtem_pos_lin(pos)-1))  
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
    return ped==cria_pedra_preta()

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
        raise ValueError('cria_tabuleiro_vazio: argumento invalido')
    if not (2<=n<=5):
        raise ValueError('cria_tabuleiro_vazio: argumento invalido')
    tab={}
    #O tabuleiro é um dicionário cujas chaves são TADs posição e os valores TADs pedra
    #O tabuleiro, mesmo que vazio ou parcialmente cheio, já tem todas chaves correspondentes às posições da dada dimensão
    for linh in range(1,2*n+1):
        for coln in range(1,2*n+1):
            tab[cria_posicao(chr(coln+96), linh)]=cria_pedra_neutra()
    return tab

def cria_tabuleiro(n, tPreto, tBranco):
    """FAZER DOCSTRINGS"""
    if not (type(n)==int and type(tPreto)==tuple and type(tBranco)==tuple):
        raise ValueError('cria_tabuleiro: argumentos invalidos')
    if not (2<=n<=5):
        raise ValueError('cria_tabuleiro: argumentos invalidos')
    tab = cria_tabuleiro_vazio(n)
    for i in tPreto:
        if tab[i]==cria_pedra_neutra():
            tab[i]=cria_pedra_preta()
        else:
            #Se a posição a que for adicionar já estiver ocupada, dá erro
            #Supostamente não deveria dar erro aqui, visto que o tabuleiro vem vazio,
            #mas pelo sim pelo não tá cá
            raise ValueError('cria_tabuleiro: argumentos invalidos')
    for i2 in tBranco:
        if tab[i2]==cria_pedra_neutra():
            tab[i2]=cria_pedra_branca()
        else:
            #Se a posição a que for adicionar já estiver ocupada, dá erro
            raise ValueError('cria_tabuleiro: argumentos invalidos')
    return tab

def cria_copia_tabuleiro(tab):
    """FAZER DOCSTRINGS"""
    return tab.copy()

def obtem_numero_orbitas(tab):
    """FAZER DOCSTRINGS"""
    for i in range(2, 6):
        if cria_posicao(chr(i*2+96), i*2)==list(tab.keys())[-1]:
            #O cria_posição devolve a posição com maiores coordenadas (última coluna e última linha)
            #Para cada número de órbitas válido (2<=n<=5)
            #Se a posição for igual à última chave do tabuleiro, então temos o número de órbitas certo
            return i
        
def obtem_pedra(tab, pos):
    """FAZER DOCSTRINGS"""
    #O tabuleiro já tem todas as posições possíveis
    #Por isso é só retornar esse valor, mesmo que seja vazio (pedra neutra)
    return tab[pos]

def obtem_linha_horizontal(tab, pos):
    """FAZER DOCSTRINGS"""
    output=()
    for i in tab.keys():
        if obtem_pos_lin(i)==obtem_pos_lin(pos):
            #O valor da linha é igual ao valor da posição
            #Logo pertence à mesma linha
            output+=((i,tab[i]),)
    return output

def obtem_linha_vertical(tab, pos):
    """FAZER DOCSTRINGS"""
    output=()
    for i in tab.keys():
        if obtem_pos_col_int(i)==obtem_pos_col_int(pos):
            #O valor da coluna é igual ao valor da posição
            #Logo pertence à mesma coluna
            output+=((i,tab[i]),)
    return output

def obtem_linhas_diagonais(tab, pos):
    """FAZER DOCSTRINGS"""
    linh, coln = obtem_pos_lin(pos),obtem_pos_col_int(pos)
    diag1 = diag2 = ()
    while coln>1 and linh>1:
        #Vai até à primeira posição da diagonal
        coln, linh = coln-1, linh-1
    while coln<=(obtem_pos_col_int(list(tab.keys())[-1])) and linh<=(obtem_pos_lin(list(tab.keys())[-1])):
        #Itera até à última posição da diagonal
        diag1+= (((coln,linh),(tab[(coln, linh)])),)
        coln, linh = coln+1, linh+1

    linh, coln = obtem_pos_lin(pos),obtem_pos_col_int(pos)
    while coln>1 and linh<(obtem_pos_lin(list(tab.keys())[-1])):
        #Vai até à primeira posição da antidiagonal
        coln, linh = coln-1, linh+1
    while coln<=(obtem_pos_col_int(list(tab.keys())[-1])) and linh>=1:
        #Itera até à última posição da antidiagonal
        diag2+= (((coln,linh),(tab[(coln, linh)])),)
        coln, linh = coln+1, linh-1

    return (diag1, diag2)

def obtem_posicoes_pedra(tab, ped):
    """FAZER DOCSTRINGS"""
    pedTup=()
    for i in list(tab.keys()):
        if tab[i]==ped:
            pedTup+=(i,)
    return ordena_posicoes(pedTup, int((list(tab.keys())[-1][0])/2))
    #A segunda expressão obtém o nº de órbitas a partr da última posição do tabuleiro
    #Ex: se a útima posição tem coluna 8, então existem 4 órbitas (metade do valor da coluna/linha)

def coloca_pedra(tab, pos, ped):
    """FAZER DOCSTRINGS"""
    tab[pos]=ped
    return tab

def remove_pedra(tab, pos, ped):
    """FAZER DOCSTRINGS"""
    tab[pos]=cria_pedra_neutra()
    return tab

def eh_tabuleiro(tab):
    if type(tab)==dict:
        for i in tab.keys():
            if not eh_posicao(i):
                return False
        for i2 in tab.values():
            if not eh_pedra(i2):
                return False
    else:
        return False
    
    #Se chegou aqui é pq o tabuleiro é válido
    return True

def tabuleiro_para_str(tab):
    currentLin=1
    linCount=1
    colCount=1
    output=[" ",]
    outputLine=""
    #Construir o cabeçalho com as letras-colunas do tabuleiro
    #O número de colunas é o comprimento de uma linha
    for i in range(len(obtem_linha_horizontal(tab, (1, 1)))):
        output.append(f"   {chr(i+97)}")
    output.append("\n")
    #Realizar para todas as linhas
    for i in obtem_linha_vertical(tab, (1, 1)):
        output.append(f"{currentLin:02d} ")
        for i2 in obtem_linha_horizontal(tab, (1, currentLin)):
            output.append(f"[{pedra_para_str(i2[1])}]")
            output.append("-")
        output.pop() #Remove o último "-"
        output.append("\n")
        
        if currentLin<len(obtem_linha_horizontal(tab, (1, 1))):
        #O valor da linha tem de ser menor que o valor da última linha
        #Porque na última linha nao realiza a adição dos traços verticais
            output.append(" ") #O primeiro espaço dos traços verticais
            for i2 in obtem_linha_horizontal(tab, (1, currentLin)):
                output.append("   |")
            output.append("\n")
        currentLin+=1

    output.pop() #Remove o último "\n"
    for i in output:
        #Colapsar todos os elementos da lista numa única string
        outputLine+=str(i)
    
    return outputLine
