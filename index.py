def limpa_tela():
    import os
    os.system('cls')
 
def main():
    print("Sistema inicializado com sucesso...")
 
    produto = {
        "codigo": "P001",
        "nome": "computador",
        "preco": 5500.00,
        "quantidade": 10,
        "categoria": "Eletrônicos"
    }
 
    print("Código:", produto["codigo"])
    print("Nome:", produto["nome"])
    print("Preço:", produto["preco"])
    print("Quantidade:", produto["quantidade"])
    print("Categoria:", produto["categoria"])
 
limpa_tela()
main()