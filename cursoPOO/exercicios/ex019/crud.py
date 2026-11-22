import sqlite3

NOME_BANCO = "cadastro.db"

def criarBanco() -> bool:
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS pessoas(
                    cod INTEGER
                    PRIMARY KEY AUTOINCREMENT,
                    nome TEXT not NULL,
                    altura REAL not NULL
                );
            """)
            db.commit()
            #db.rollback() cancela mas não precisa com with
        return True
    except sqlite3.Error as e:
        print(f"Erro no banco de dados: {e}")
        return False

def cadastrar_pessoa(nome:str, altura:float) -> bool:
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            val_nome = nome.strip()
            val_altura = str(altura).strip().replace(",", ".")
            if not val_nome or not val_altura:
                return False
            try:
                v_altura = float(val_altura)
            except ValueError:
                return False
            cur.execute(f"INSERT INTO pessoas (nome, altura) VALUES ('{nome}','{altura}')")
            #cur.executemany
            db.commit()
            return True
    except sqlite3.Error as e:
        print(f"Erro no banco de dados: {e}")
        return False

def listar_pessoas() -> bool:
    try:
        total = 0
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("SELECT * FROM pessoas LIMIT 15") # ORDER BY nome
            print()
            for total, item in enumerate(cur, start=1):
                print(f"{item[0]:<6}{item[1]:<28}", end="")
                try:
                    tam = item[2]
                    if tam >= 0.628 and tam <= 2.51:
                        print(f"{tam:.2f}m")
                    else:
                        raise ValueError
                except ValueError:
                    print(f"{'Altura Inválida'}")
            print(f"{("Nenhum registro encontrado" if total == 0 else f"\n{total} Pessoa(s) encontrada(s)")}") # if not cur.fetchone()
            return True
    except sqlite3.Error as e:
        print(f"Erro no banco de dados: {e}")
        return False

def atualizar_pessoa() -> bool:
    pass

def excluir_pessoa() -> bool:
    pass

def buscar_por_nome(busca:str) -> bool:
    try:
        total = 0
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute(f"SELECT * FROM pessoas WHERE 1=1 AND nome LIKE ? ORDER BY nome LIMIT 15", (f"%{busca}%",))
            for total, item in enumerate(cur, start=1):
                print(f"{item[0]:<6}{item[1]:<28}", end="")
                try:
                    tam = item[2]
                    if tam >= 0.628 and tam <= 2.51:
                        print(f"{tam:.2f}m")
                    else:
                        raise ValueError
                except ValueError:
                    print(f"{'Altura Inválida'}")
            print(f"{("Nenhum registro encontrado com '"+busca+"'" if total == 0 else f"\n{total} Pessoa(s) encontrada(s)")}")
            return True
    except sqlite3.Error as e:
        print(f"Erro no banco de dados: {e}")
        return False
