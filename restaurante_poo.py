# 1. Definição da Classe Restaurante
class Restaurante:
    """
    Representa um restaurante com nome e uma lista de avaliações.
    """
    def __init__(self, nome, avaliacoes):
        """
        Inicializa um novo objeto Restaurante.

        Args:
            nome (str): O nome do restaurante.
            avaliacoes (list): Uma lista de notas (números) dos clientes.
        """
        self.nome = nome
        self.avaliacoes = avaliacoes

    def calcular_media(self):
        """
        Calcula e retorna a média das avaliações do restaurante.
        Retorna 0 se não houver avaliações para evitar erros.
        """
        if not self.avaliacoes:
            return 0
        
        media = sum(self.avaliacoes) / len(self.avaliacoes)
        return media

    def verificar_avaliacao(self):
        """
        Verifica a situação do restaurante com base na média das notas.
        """
        media = self.calcular_media()
        if media >= 7.0:
            return "Bem avaliado"
        else:
            return "Mal avaliado"

# --- Programa Principal ---

# 2. Criar uma lista de objetos Restaurante
lista_de_restaurantes = [
    Restaurante("Pizzaria de 20 conto", [9, 10, 8.5, 9.5, 7.5]),
    Restaurante("Hamburgueria do Sebosão", [6, 5.5, 7, 4, 6.5]),
    Restaurante("Sushi Do peixe cru", [9.5, 10, 10, 9]),
    Restaurante("Cantina da Tia Zilda", [7, 6, 8, 7.5, 8.2]),
    Restaurante("BARril", [4, 5, 3.5])
]

# 🚀 Variáveis para o Desafio Extra
bem_avaliados_count = 0
mal_avaliados_count = 0
melhor_restaurante = None
maior_media = -1 # Inicia com um valor baixo para garantir que a primeira média seja maior

print("="*35)
print("     AVALIAÇÃO DE RESTAURANTES     ")
print("="*35 + "\n")

# 3. Usar um 'for' para percorrer a lista
for restaurante in lista_de_restaurantes:
    # Chama os métodos para obter os dados
    media_atual = restaurante.calcular_media()
    situacao = restaurante.verificar_avaliacao()
    
    # Mostra os resultados para cada restaurante
    print(f"Nome: {restaurante.nome}")
    print(f"Média das Avaliações: {media_atual:.2f}") # Formata para 2 casas decimais
    print(f"Situação: {situacao}")
    print("-" * 25)

    # 🚀 Lógica do Desafio Extra
    # Conta quantos são bem ou mal avaliados
    if situacao == "Bem avaliado":
        bem_avaliados_count += 1
    else:
        mal_avaliados_count += 1
    
    # Verifica se este restaurante tem a maior média até agora
    if media_atual > maior_media:
        maior_media = media_atual
        melhor_restaurante = restaurante

# 🚀 Seção para mostrar os resultados do Desafio Extra
print("\n" + "="*35)
print("       RESUMO DAS AVALIAÇÕES       ")
print("="*35)

print(f"\nTotal de restaurantes bem avaliados: {bem_avaliados_count}")
print(f"Total de restaurantes mal avaliados: {mal_avaliados_count}")

# Verifica se um melhor restaurante foi encontrado antes de imprimir
if melhor_restaurante:
    print(f"\n🏆 Restaurante com a maior nota média:")
    print(f"   -> {melhor_restaurante.nome} (Média: {maior_media:.2f})")
else:
    print("\nNão foi possível determinar o restaurante com a maior nota.")