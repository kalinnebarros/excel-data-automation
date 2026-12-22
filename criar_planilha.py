
import pandas as pd

dados = {
    "nome": [
        " Maria Silva ",
        "João Santos",
        "Ana Oliveira",
        "Maria Silva",
        "Pedro Costa",
        "Carla Souza",
        "Lucas Lima"
    ],
    "email": [
        "maria@gmail.com",
        "joao@email",
        "ana@hotmail.com",
        "maria@gmail.com",
        "pedro@gmail.com",
        None,
        "lucas@hotmail.com"
    ],
    "idade": [
        25,
        30,
        22,
        25,
        150,
        19,
        28
    ]
}

df = pd.DataFrame(dados)

df.to_excel("data/entrada/clientes.xlsx", index=False)

print("Planilha criada com sucesso!")
