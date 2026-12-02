class Aluno:
    def __init__(self, nome, nota_inicial):
        self.nome = nome
        #Atributo privado (protegido com __):
        self.__nota = 0.0
        #Valida a nota já no momento do cadastro:
        self.set_nota(nota_inicial)
    # GETTER: devolve o valor privado para leitura

    def get_nota(self):
        return self.__nota
    # SETTER: valida a regra antes de alterar

    def set_nota(self, nova_nota):
        if 0 <= nova_nota <= 10:
            self.__nota = nova_nota
            return True
        else:
            print("❌ Nota deve ser entre 0 e 10!")
            return False
        
# Guarda cada objeto Aluno na memória:
lista_aluno = []

while True:
    print("\n1 - Cadastrar | 2 - Listar")
    print("3 - Atualizar | 4 - Excluir | 0 - Sair")
    opcao = input("Escolha uma opção: ")
    if opcao == "1": # CREATE
        nome = input("Nome do aluno: ")
        nota = float(input("Nota (0 a 10): "))
        novo_aluno = Aluno(nome, nota)
        lista_aluno.append(novo_aluno)
    elif opcao == "2": #READ
        for aluno in lista_aluno:
            print(f"{aluno.nome} | Nota: {aluno.get_nota()}")
    elif opcao == "3": # UPDATE
        busca = input("Nome do aluno: ")
        for aluno in lista_aluno:
            if aluno.nome.lower() == busca.lower():
                nova = float(input("Nova nota: "))
                # Usa o setter encapsulado:
                if aluno.set_nota(nova):
                    print("✅ Nota atualizada!")
    elif opcao == "4": #DELETE
        busca = input("Nome para excluir: ")
        for aluno in lista_aluno:
            if aluno.nome.lower() == busca.lower():
                lista_aluno.remove(aluno)
                print("🗑️ Aluno removido!"); break
    elif opcao == "0":
        break