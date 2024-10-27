# This is the Python script for your project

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
    Recebe também o indicador `ort` que identifica se são todas as posições adjacentes ou só as ortogonais
    ACABAR DOCSTRING"""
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
#A representação da pedra é um inteiro: 1 para pedra preta, -1 para pedra branca e 0 para pedra neutra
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
    return arg in (cria_pedra_branca(), cria_pedra_preta(), cria_pedra_neutra())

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
        if obtem_pedra(tab, i)==cria_pedra_neutra():
            tab[i]=cria_pedra_preta()
        else:
            #Se a posição a que for adicionar já estiver ocupada, dá erro
            #Supostamente não deveria dar erro aqui, visto que o tabuleiro vem vazio,
            #mas pelo sim pelo não tá cá
            raise ValueError('cria_tabuleiro: argumentos invalidos')
    for i2 in tBranco:
        if obtem_pedra(tab, i2)==cria_pedra_neutra():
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
    return int(obtem_pos_col_int(list(tab.keys())[-1])/2)
        #A ultima posição do tabuleiro é a que tem o maior valor de coluna e linha
        #E como o tabuleiro é quadradado, o valores da coluna e linha são iguais
        #Por isso usa-se qualquer um deles (usei a coluna) e divide-se por 2 (porque cada óbita tem 2 colunas/linhas)

        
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
            output+=((i,obtem_pedra(tab, i)),)
    return output

def obtem_linha_vertical(tab, pos):
    """FAZER DOCSTRINGS"""
    output=()
    for i in tab.keys():
        if obtem_pos_col_int(i)==obtem_pos_col_int(pos):
            #O valor da coluna é igual ao valor da posição
            #Logo pertence à mesma coluna
            output+=((i,obtem_pedra(tab, i)),)
    return output

def obtem_linhas_diagonais(tab, pos):
    """FAZER DOCSTRINGS"""
    linh, coln = obtem_pos_lin(pos),obtem_pos_col_int(pos)
    diag1 = diag2 = ()
    while coln>1 and linh>1:
        #Vai até à primeira posição da diagonal
        coln, linh = coln-1, linh-1
    while coln<=(obtem_numero_orbitas(tab)*2) and linh<=(obtem_numero_orbitas(tab)*2):
        #Itera até à última posição da diagonal
        diag1+= (((coln,linh),(tab[(coln, linh)])),)
        coln, linh = coln+1, linh+1

    linh, coln = obtem_pos_lin(pos),obtem_pos_col_int(pos)
    while coln>1 and linh<(obtem_numero_orbitas(tab)*2):
        #Vai até à primeira posição da antidiagonal
        coln, linh = coln-1, linh+1
    while coln<=(obtem_numero_orbitas(tab)*2) and linh>=1:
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
    return ordena_posicoes(pedTup, obtem_numero_orbitas(tab))

def coloca_pedra(tab, pos, ped):
    """FAZER DOCSTRINGS"""
    tab[pos]=ped
    return tab

def remove_pedra(tab, pos):
    """FAZER DOCSTRINGS"""
    tab[pos]=cria_pedra_neutra()
    return tab

def eh_tabuleiro(tab):
    """FAZER DOCSTRINGS"""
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

def tabuleiros_iguais(tab1, tab2):
    """FAZER DOCSTRINGS"""
    return eh_tabuleiro(tab1) and eh_tabuleiro(tab2) and tab1==tab2

def tabuleiro_para_str(tab):
    """FAZER DOCSTRINGS"""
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

def move_pedra(tab, pos_init, pos_aft):
    """FAZER DOCSTRINGS"""
    #O valor da nova posição é o valor da posição antiga
    #A posição antiga passa a ficar desocupada, ou seja, é uma pedra neutra
    tab[pos_aft]=obtem_pedra(tab, pos_init)
    tab[pos_init]=cria_pedra_neutra()
    return tab

def obtem_posicao_seguinte(tab, pos, clockwise):
    """FAZER DOCSTRINGS"""
    def dist(pos, posc):
        return max(abs(obtem_pos_col_int(pos)-posc[0]), abs(obtem_pos_lin(pos)-posc[1]))
    posOrbital=[]
    poscentral = ((1+2*obtem_numero_orbitas(tab))/2, (1+2*obtem_numero_orbitas(tab))/2)
    adj=obtem_posicoes_adjacentes(pos, obtem_numero_orbitas(tab),  False)
    #[Acima, direita, abaixo, esquerda]
    adjMesmaDist=()
    
    for i in adj:
        if dist(i, poscentral)==dist(pos, poscentral):
            #A nova posição tem que ter a mesma distância ao centro que a posição incicial
            adjMesmaDist+=(i,)
            #(direita, esquerda) ou (cima, baixo) ou (baixo, esquerda) ou (cima, esquerda), etc...
            #Vai ter sempre só 2 elementos

    if adjMesmaDist[0] == (obtem_pos_col_int(pos),obtem_pos_lin(pos)-1) and adjMesmaDist[1] == (obtem_pos_col_int(pos),obtem_pos_lin(pos)+1) and obtem_pos_col_int(pos)>obtem_pos_col_int(poscentral):
        #  /\    |
        #  |  ,  |  e está à direita do centro  >> Vai ser a segunda posição da lista para sentido horário
        #  |    \/
        return adjMesmaDist[-1] if clockwise else adjMesmaDist[0]
    
    elif adjMesmaDist[0] == (obtem_pos_col_int(pos)+1,obtem_pos_lin(pos)) and adjMesmaDist[1] == (obtem_pos_col_int(pos)-1,obtem_pos_lin(pos)) and obtem_pos_lin(pos)>obtem_pos_lin(poscentral):
        
        #  --> , <-- e está abaixo do centro  >> Vai ser a segunda posição da lista para sentido horário
        return adjMesmaDist[-1] if clockwise else adjMesmaDist[0]

    elif adjMesmaDist[0] == (obtem_pos_col_int(pos),obtem_pos_lin(pos)-1) and adjMesmaDist[1] == (obtem_pos_col_int(pos)-1,obtem_pos_lin(pos)):
        
        #  /\
        #  |  ,  <--  (canto inferior direito da òrbita)  >> Vai ser a segunda posição da lista para sentido horário
        #  |
        return adjMesmaDist[-1] if clockwise else adjMesmaDist[0]
        
    else:
        return adjMesmaDist[0] if clockwise else adjMesmaDist[-1]
  
def roda_tabuleiro(tab):
    """FAZER DOCSTRINGS"""
    tab_new=tab.copy()
    for i in tab.keys():
        #Cada chave é única e corresponde a uma e só uma posição
        #Ou seja, ao copiar os valores para o novo tabuleiro, não deve haver conflitos entre pedras
        tab_new[obtem_posicao_seguinte(tab, i, False)]=tab[i]
    for i in tab_new.keys():
        #Substituir os valores do tabuleiro temporário no tabuleiro original
        tab[i]=tab_new[i]
    return tab

def verifica_linha_pedras(tab, pos, ped, k):
    """FAZER DOCSTRINGS"""
    def verifica_linha_pedras_aux(elem, tab, pos, ped, k):
        elemSeq=[] #Lista para guardar a sequência detetada temporariamente
        for i in elem:
            if len(elemSeq)>=k and pos in elemSeq:
                #Já temos uma sequência que cumpre os requisitos, já nem é preciso correr mais a função
                return True
            elif len(elemSeq)==0:
                #A lista começa vazia, por isso temos de adicionar o primeiro elemento da lista e começar a avaliação para o segundo
                elemSeq.append(i[0])
            elif i[1]==obtem_pedra(tab, elemSeq[-1]):
                #Estamos perante uma sequência, ou seja, o valor atualmente lido é igual ao anterior
                elemSeq.append(i[0])
            else:
                #O valor não é igual, ou seja, já não existe sequência
                elemSeq.clear()
                elemSeq.append(i[0]) #Volta a adicionar o último valor para a próxima verificação funcionar

        if len(elemSeq)>=k and (pos in elemSeq):
            #Se houver sequência mas acabar o for loop, deve checar aqui se é sequência
            return True
        #Se saiu do for loop e não retornou antes é porque não há sequência
        return False
    
    if verifica_linha_pedras_aux(obtem_linha_vertical(tab, pos), tab, pos, ped, k):
        return True
    elif verifica_linha_pedras_aux(obtem_linha_horizontal(tab, pos), tab, pos, ped, k):
        return True
    elif verifica_linha_pedras_aux(obtem_linhas_diagonais(tab, pos)[0], tab, pos, ped, k):
        return True
    elif verifica_linha_pedras_aux(obtem_linhas_diagonais(tab, pos)[1], tab, pos, ped, k):
        return True
    else:
        return False
    
def eh_vencedor(tab, ped):
    """FAZER DOCSTRINGS"""
    for i in obtem_posicoes_pedra(tab, ped):
        if verifica_linha_pedras(tab, i, ped, 2*obtem_numero_orbitas(tab)):
            return True
    return False

def eh_fim_jogo(tab):
    """FAZER DOCSTRINGS"""
    return  eh_vencedor(tab, cria_pedra_branca()) or eh_vencedor(tab, cria_pedra_preta())

def escolhe_movimento_manual(tab):
    """FAZER DOCSTRINGS"""
    def verifica_posicao(str):
        #Função auxiliar para verificar se a posição inserida pelo utilizador é válida
        #Nunca retorna erros
        if not (type(str[0])==str and str[1:].isdigit()):
            return False
        if not (2<=len(str)<=3 and ord(str[0]) in tuple(range(97, 107)) and 1<=str[1:]<=10):
            return False
        return True
    
    breakTrigger=False
    while not breakTrigger:
        x = input("Escolha uma posicao livre:")
        if not verifica_posicao(x):
            continue
        else:
            y=str_para_posicao(x)
            if eh_posicao(y):        
                if eh_posicao_valida(y, obtem_numero_orbitas(tab)): 
                    #Verificar se a posição inserida é uma posição válida
                    #A expressão serve para calcular o número de órbitas
                    if not eh_pedra_jogador(obtem_pedra(tab, y)):  #Verificar se a posição inserida é uma posição livre
                        breakTrigger=True
    return y

def escolhe_movimento_auto(tab, ped, lvl):
    """FAZER DOCSTRINGS"""
    n=obtem_numero_orbitas(tab)
    k=2*n

    if lvl=='facil':
        tabOneRotation = roda_tabuleiro(tab.copy())
        for i in ordena_posicoes(tuple(tabOneRotation.keys()), n):
            #i corresponde ao valor do tuplo que contém as posições ordenadas de menor>>maior órbita (ordem do tabuleiro)
            #Na menor órbita é a prioridade
            for i2 in obtem_posicoes_pedra(tabOneRotation, ped):
                #i2 corresponde ao valor do tuplo que contém todas as posições do jogador selecionado
                if (i in obtem_posicoes_adjacentes(i2, n, True)) and not eh_pedra_jogador(obtem_pedra(tabOneRotation, i)):
                    #A posição de menor órbita tem de ser adjacente a uma das peças do jogador selecionado
                    #e tem de estar livre
                    #O roda_tabuleiro obtem a posição seguinte no sentido anti-horário
                    #Para voltar a posição anterior, é só rodar no sentido horário
                    return obtem_posicao_seguinte(tabOneRotation, i, True)

        #se o programa chegou aqui é porque não arranjou nenhuma posição adjacente para jogar
        #ou seja, tem de jogar na posição livre mais perto do centro
        for j in ordena_posicoes(tuple(tab.keys()), n):
            if not eh_pedra_jogador(obtem_pedra(tab, j)):
                return j
            

    elif lvl=='normal':
        tabOneRotation = roda_tabuleiro(tab.copy())
        livres = obtem_posicoes_pedra(tabOneRotation, cria_pedra_neutra())
        for l in range(k,0,-1):
            #Começa pelo maior valor de k e vai diminuindo se não encontrar nenhuma posição
            for pos1 in livres:
                tab1 = coloca_pedra(tabOneRotation.copy(),pos1,ped)
                if verifica_linha_pedras(tab1,pos1,ped,l):
                    #Se a pedra a colocar cria uma linha vencedora, então temos de a colocar no tabuleiro original
                    #para isso é obter a posição seguinte no sentido contrário à rotação (neste caso, sentido horário)
                    return obtem_posicao_seguinte(tabOneRotation, pos1, True)
                
            #Se não encontrou nenhuma posição onde ganhe à 1ª jogada, então tem de impedir o adversário
            tabTwoRotation = roda_tabuleiro(tabOneRotation.copy())
            livres2 = obtem_posicoes_pedra(tabTwoRotation, cria_pedra_neutra())
            for pos2 in livres2:
                tab2 = coloca_pedra(tabTwoRotation.copy(),pos2,-ped)
                #O "-ped" obtém a pedra do adversário
                if verifica_linha_pedras(tab2,pos2,-ped,l):
                    #Se a pedra do adversário faz linha após 2 rotações, então jogamos nessa posição no tab. original agora
                    #Para isso, temos de obter a posição seguinte 2 veses no sentido contrário à rotação (sentido horário)
                    return obtem_posicao_seguinte(tabTwoRotation, obtem_posicao_seguinte(tabTwoRotation, pos2, True), True)
                
def orbito(n, modo, jog):
    """FAZER DOCSTRINGS"""
    if not (n in list(range(2,6)) and modo in ('facil', 'normal', '2jogadores') and jog in ('O', 'X')):
        raise ValueError('orbito: argumentos invalidos')
    print(f"Bem-vindo ao ORBITO-{n}.")
    if modo=='facil':
        print("Jogo contra o computador (facil).")
        print(f"O jogador joga com {jog}.")
    elif modo=='normal':
        print("Jogo contra o computador (normal).")
        print(f"O jogador joga com {jog}.")
    else:
        print("Jogo para dois jogadores.")
    
    playerToPlay="me" if jog=='X' else "pc" #Começa sempre o jogador com as pedras pretas
    myPieces=cria_pedra_preta() if jog=='X' else cria_pedra_branca()
    pcPieces=cria_pedra_branca() if jog=='X' else cria_pedra_preta()
    tab = cria_tabuleiro_vazio(n)
    print(tabuleiro_para_str(tab))
    #Para o modo de 2 jogadores, o jogador1 é o myPieces e o jogador2 é o pcPieces
    while not eh_fim_jogo(tab):
        if playerToPlay=="me":
            print("Turno do jogador.") if modo in ('facil', 'normal') else print(f"Turno do jogador {pedra_para_str(myPieces)}.")
            posToAdd=escolhe_movimento_manual(tab)
            coloca_pedra(tab, posToAdd, myPieces)
            playerToPlay="pc" #Eu já joguei/jogador1 jogou, agora o próximo é o computador/jogador2
            #Verificar se o eu/jogador1 ganhou com esta jogada
            print(tabuleiro_para_str(tab))
            if verifica_linha_pedras(tab,posToAdd, myPieces, 2*n): #Se for true, eu ganhei/jogador1 ganhou
                print("VITORIA") if modo in ('facil', 'normal') else print(f"VITORIA DO JOGADOR {pedra_para_str(myPieces)}.")
                return myPieces
        elif playerToPlay=="pc":
            print(f"Turno do jogador {pedra_para_str(pcPieces)}.") if modo=='2jogadores' else None
            posToAdd=(escolhe_movimento_auto(tab, pcPieces, modo) if modo in ('facil', 'normal') else escolhe_movimento_manual(tab))
            coloca_pedra(tab, posToAdd, pcPieces)
            playerToPlay="me" #O computador/jogador2 jogou, por isso sou eu
            print(tabuleiro_para_str(tab))
            #Verificar se o pc/jogador2 ganhou com esta jogada
            if verifica_linha_pedras(tab, posToAdd, pcPieces, 2*n): #Se for true, o computador/jogador1 ganhou
                print("DERROTA") if modo in ('facil', 'normal') else print(f"VITORIA DO JOGADOR {pedra_para_str(pcPieces)}.")
                return pcPieces