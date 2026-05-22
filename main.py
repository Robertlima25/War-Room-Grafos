import collections

class RedeWarRoom:
    def __init__(self):
        self.grafo = collections.defaultdict(set)
    
    def adicionar_conexao(self, u, v):
        self.grafo[u].add(v)
        self.grafo[v].add(u)
    
    def obter_todas_arestas(self):
        arestas = set()
        for u in self.grafo:
            for v in self.grafo[u]:
                if u < v:
                    arestas.add((u, v))
                else:
                    arestas.add((v, u))
        return list(arestas)

    def calcular_vertex_cover_aproximado(self):
        arestas_restantes = self.obter_todas_arestas()
        cobertura = set()

        while arestas_restantes:
            u, v = arestas_restantes[0]
            cobertura.add(u)
            cobertura.add(v)
            
            arestas_restantes = [
                (x, y) for (x, y) in arestas_restantes 
                if x != u and x != v and y != u and y != v
            ]
            
        return cobertura

def main():
    print("=" * 60)
    print("   SIMULAÇÃO DE WAR ROOM - MONITORAMENTO DE INFRAESTRUTURA   ")
    print("=" * 60)
    
    rede = RedeWarRoom()
    
    print("\n[1] Entrada de Dados da Rede")
    print("Digite as conexões no formato 'origem destino' (ex: ServidorA ServidorB).")
    print("Digite 'fim' para encerrar.\n")
    
    contador = 1
    while True:
        entrada = input(f"Conexão {contador}: ").strip()
        if entrada.lower() == 'fim':
            break
            
        partes = entrada.split()
        if len(partes) != 2:
            print("⚠️ Entrada inválida! Use o formato: Origem Destino")
            continue
            
        u, v = partes[0], partes[1]
        rede.adicionar_conexao(u, v)
        contador += 1

    if not rede.grafo:
        print("\n❌ Nenhum dado foi inserido.")
        return

    print("\n" + "=" * 60)
    print("   RESULTADO DA ANÁLISE DE INCIDENTE (VERTEX COVER)   ")
    print("=" * 60)
    
    vertices_escolhidos = rede.calcular_vertex_cover_aproximado()
    
    print(f"\n🔹 Servidores Críticos a Monitorar (Vértices Escolhidos):")
    print(f"   {sorted(list(vertices_escolhidos))}")
    print(f"\n🔹 Tamanho da Cobertura: {len(vertices_escolhidos)}")
    
    print("\n🔹 Validação de Cobertura das Conexões:")
    todas_arestas = rede.obter_todas_arestas()
    for u, v in todas_arestas:
        status = "✅ Coberta" if (u in vertices_escolhidos or v in vertices_escolhidos) else "❌ NÃO COBERTA"
        print(f"   Conexão [{u} <-> {v}] -> {status}")

if __name__ == "__main__":
    main()