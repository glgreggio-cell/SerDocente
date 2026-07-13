import random
import pandas as pd

nomes_educacao = [
    "Paulo", "Anísio", "Darcy", "Florestan", "Demerval", "Moacir", "Rubem", 
    "Magda", "Emília", "Eric", "Jean", "Lev", "John", "Marina", "Émile", 
    "Friedrich", "Rudolf", "Henri", "Nancy", "Carl", "Gyorgy", "Edgar", 
    "Nadejda", "Pierre", "Theodor",  "Michel", "Eneida", "Antonio"
]

sobrenomes_educacao = [
    "Freire", "Teixeira", "Ribeiro", "Fernandes", "Saviani", "Gadotti", "Alves", 
    "Soares", "Ferreiro", "Hobsbawm", "Piaget", "Vygotsky", "Dewey", "Avelar", 
    "Durkheim", "Lukacs", "Steiner", "Wallon", "Fraser", "Rogers", "Papert", 
    "Morin", "Krupskaya", "Bourdieu", "Adorno", "Foucault", "Shiroma", "Gramsci"
]


ARQUIVO_ENTRADA = 'comentarios_live_B9UUFgHhH1g.csv'  
ARQUIVO_SAIDA = 'comentarios_anonimizados.csv'
CHAVE_AUDITORIA = 'chave_anonimizacao.csv'

df = pd.read_csv(ARQUIVO_ENTRADA, encoding='utf-8-sig')


nome_coluna_b = df.columns[1] 

comentadores_reais = df[nome_coluna_b].dropna().unique()
total_comentadores = len(comentadores_reais)

print(f"Total de comentadores únicos encontrados na Coluna B: {total_comentadores}")


combinações_possiveis = [f"{n} {s}" for n in nomes_educacao for s in sobrenomes_educacao]


random.seed(42) 
random.shuffle(combinações_possiveis)

if len(combinações_possiveis) < total_comentadores:
    raise ValueError(f"Você tem {total_comentadores} comentadores únicos, mas a lista só suporta até {len(combinações_possiveis)} combinações!")

pseudonimos_selecionados = combinações_possiveis[:total_comentadores]

dicionario_mapeamento = dict(zip(comentadores_reais, pseudonimos_selecionados))

df_chave = pd.DataFrame(list(dicionario_mapeamento.items()), columns=['Nome_Real', 'Nome_Academico'])
df_chave.to_csv(CHAVE_AUDITORIA, index=False, encoding='utf-8-sig')
print(f"Chave de desanonimização salva em: {CHAVE_AUDITORIA}")

df[nome_coluna_b] = df[nome_coluna_b].map(dicionario_mapeamento)

df.to_csv(ARQUIVO_SAIDA, index=False, encoding='utf-8-sig')
print(f"Planilha anonimizada gerada com sucesso em: {ARQUIVO_SAIDA}")
