import sqlite3

conexao = sqlite3.connect('empresa.db')
cursor = conexao.cursor()

# 1. Criar tabela produtos
cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    categoria TEXT,
    preco REAL
)
""")

# 2. Inserir 5 produtos
cursor.execute("INSERT INTO produtos (nome, categoria, preco) VALUES (?, ?, ?)", ("Camisa", "Roupas", 50))
cursor.execute("INSERT INTO produtos (nome, categoria, preco) VALUES (?, ?, ?)", ("Calça", "Roupas", 120))
cursor.execute("INSERT INTO produtos (nome, categoria, preco) VALUES (?, ?, ?)", ("Tênis", "Calçados", 200))
cursor.execute("INSERT INTO produtos (nome, categoria, preco) VALUES (?, ?, ?)", ("Sandália", "Calçados", 80))
cursor.execute("INSERT INTO produtos (nome, categoria, preco) VALUES (?, ?, ?)", ("Boné", "Acessórios", 40))

conexao.commit()

print("\nProdutos com preço maior que 100:")
cursor.execute("SELECT * FROM produtos WHERE preco > 100")
for linha in cursor.fetchall():
    print(linha)

cursor.execute("UPDATE produtos SET preco = 60 WHERE nome = 'Camisa'")
conexao.commit()
print("\nProduto atualizado!")

cursor.execute("DELETE FROM produtos WHERE nome = 'Boné'")
conexao.commit()
print(" roduto deletado!")

print("\nQuantidade de produtos por categoria:")
cursor.execute("""
SELECT categoria, COUNT(*) 
FROM produtos 
GROUP BY categoria
""")

for linha in cursor.fetchall():
    print(linha)

conexao.close()