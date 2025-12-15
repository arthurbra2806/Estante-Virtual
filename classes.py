import json
import os

class ItemBiblioteca:
    def __init__(self, id_item, titulo, ano):
        self.id = id_item
        self.titulo = titulo
        self.ano = ano
    
    def get_info(self):
        return f"{self.titulo} ({self.ano})"

class Livro(ItemBiblioteca):
    def __init__(self, id_item, titulo, ano, autor):
        super().__init__(id_item, titulo, ano)
        self.tipo = "livro"
        self.autor = autor
    
    def get_info(self):
        return f"Livro: {self.titulo} por {self.autor}"

class Filme(ItemBiblioteca):
    def __init__(self, id_item, titulo, ano, diretor):
        super().__init__(id_item, titulo, ano)
        self.tipo = "filme"
        self.diretor = diretor
    
    def get_info(self):
        return f"Filme: {self.titulo} dirigido por {self.diretor}"

class Revista(ItemBiblioteca):
    def __init__(self, id_item, titulo, ano, edicao):
        super().__init__(id_item, titulo, ano)
        self.tipo = "revista"
        self.edicao = edicao
    
    def get_info(self):
        return f"Revista: {self.titulo} edição {self.edicao}"

class BancoDados:
    def __init__(self):
        self.usuarios = {"admin": "1234"}
        self.itens = []
        self.carregar_dados()
    
    def carregar_dados(self):
        try:
            if os.path.exists("app/views/dados/banco.json"):
                with open("app/views/dados/banco.json", "r") as f:
                    dados = json.load(f)
                    self.itens = []
                    for item_data in dados.get("itens", []):
                        if item_data["tipo"] == "livro":
                            item = Livro(item_data["id"], item_data["titulo"], item_data["ano"], item_data["extra"])
                        elif item_data["tipo"] == "filme":
                            item = Filme(item_data["id"], item_data["titulo"], item_data["ano"], item_data["extra"])
                        elif item_data["tipo"] == "revista":
                            item = Revista(item_data["id"], item_data["titulo"], item_data["ano"], item_data["extra"])
                        else:
                            item = ItemBiblioteca(item_data["id"], item_data["titulo"], item_data["ano"])
                        self.itens.append(item)
        except:
            self.itens = []
    
    def salvar_dados(self):
        dados_salvar = []
        for item in self.itens:
            item_dict = {
                "id": item.id,
                "tipo": item.tipo,
                "titulo": item.titulo,
                "ano": item.ano,
                "extra": item.autor if hasattr(item, 'autor') else item.diretor if hasattr(item, 'diretor') else item.edicao if hasattr(item, 'edicao') else ""
            }
            dados_salvar.append(item_dict)
        
        os.makedirs("app/views/dados", exist_ok=True)
        with open("app/views/dados/banco.json", "w") as f:
            json.dump({"itens": dados_salvar}, f, indent=2)
    
    def fazer_login(self, usuario, senha):
        return self.usuarios.get(usuario) == senha
    
    def adicionar_item(self, tipo, titulo, ano, extra):
        novo_id = len(self.itens) + 1
        if tipo == "livro":
            item = Livro(novo_id, titulo, ano, extra)
        elif tipo == "filme":
            item = Filme(novo_id, titulo, ano, extra)
        elif tipo == "revista":
            item = Revista(novo_id, titulo, ano, extra)
        else:
            return
        
        self.itens.append(item)
        self.salvar_dados()
    
    def remover_item(self, item_id):
        self.itens = [item for item in self.itens if item.id != item_id]
        self.salvar_dados()