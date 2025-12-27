import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import random

def dados_ficticios(num_registros=600):
    print(f"Iniciando a geração de {num_registros} registros de vendas...")

    produtos = {
        'Laptop Gamer': {'categoria': 'Eletronicos', 'preco': 7500.00},
        'Mouse Vertical': {'categoria': 'Acessórios', 'preco': 250.00},
        'Teclado Mecânico': {'categoria': 'Acessórios', 'preco': 550.00},
        'Monitor Ultrawide': {'categoria': 'Eletronicos', 'preco': 2800.00},
        'Cadeira Gamer': {'categoria': 'Móveis', 'preco': 1200.00},
        'Headset 7.1': {'categoria': 'Acessórios', 'preco': 800.00},
        'Placa de Vídeo': {'categoria': 'Acessórios', 'preco': 4500.00},
        'SSD 1 TB': {'categoria': 'Hardware', 'preco': 450.00}
    }

    lista_produtos = list(produtos.keys())
    cidades_estados = {
        'São Paulo': 'SP', 'Rio de Janeiro': 'RJ', 'Belo Horizonte': 'MG',
        'Porto Alegre': 'RS', 'Salvador': 'BA', 'Curitiba': 'PR', 'Fortaleza': 'CE'
    }
    lista_cidades = list(cidades_estados.keys())
    dados_vendas = []
    data_inicial = datetime(2026, 1, 1)

    for i in range(num_registros):
        produto_nome = random.choice(lista_produtos)
        cidade = random.choice(lista_cidades)
        quantidade = np.random.randint(1, 8)
        data_pedido = data_inicial + timedelta(days=int(i / 5), hours=random.randint(0, 23))

        if produto_nome in ['Mouse Vertical', 'Teclado Mecânico']:
            preco_unitario = produtos[produto_nome]['preco'] * np.random.uniform(0.9, 1.0)
        else:
            preco_unitario = produtos[produto_nome]['preco']

        dados_vendas.append({
            'ID_Pedido': 1000 + i,
            'Data_Pedido': data_pedido,
            'Nome_Produto': produto_nome,
            'Categoria': produtos[produto_nome]['categoria'],
            'Preco_Unitario': round(preco_unitario, 2),
            'Quantidade': quantidade,
            'ID_Cliente': np.random.randint(100, 150),
            'Cidade': cidade,
            'Estado': cidades_estados[cidade]
        })

    print('Geração de dados concluída.\n')
    return pd.DataFrame(dados_vendas)

#gera os dados
df_vendas = dados_ficticios(500)

print(df_vendas)

print(type(df_vendas))

#exibe 5 primeiras linhas
print('Visualização das primeiras 5 linhas: ',df_vendas.head())

#5 últimas linhas
print('As cinco últimas linhas: ',df_vendas.tail())

#exibe informações gerais sobre o dataframe
print('Total de registros e colunas: ',df_vendas.info())

#resumo estatistico 
print('estátistica: ',df_vendas.describe())

#tipo de dados
print('Tipos de dados: ',df_vendas.dtypes)

#verificando a coluna data
df_vendas['Data_Pedido'] = pd.to_datetime(df_vendas['Data_Pedido'])
print("Visualização da engenharia de atributos: ")
#engenharia de atributos
df_vendas['Faturamento'] = df_vendas['Preco_Unitario'] * df_vendas['Quantidade']
#engenharia de atributo com função lambda para criar uma coluna com status de entrega
df_vendas['Status_Entrega'] = df_vendas['Estado'].apply(lambda estado: 'Rápida' if estado in
                                                ['SP','RJ', 'MG'] else 'Normal')
print('informação: ',df_vendas.info())
#exibe 5 linhas gerais sobre o dataframe
print('Linhas gerais do Dataframe: ', df_vendas.info())

print("Top 10 produtos mais vendidos.")

#agrupamento por nome do produto, soma a quantidade e ordena para encotnrar os mais vendidos
top_10_produtos = df_vendas.groupby('Nome_Produto')['Quantidade'].sum().sort_values(ascending = False).head(10)
#exibir resultado dos produtos
print(top_10_produtos)

#definição estilo gráfico
sns.set_style("whitegrid")
#cria figura e eixo
plt.figure(figsize=(12,7))

#cria o gráfico de barras na horizontal
top_10_produtos.sort_values(ascending=True).plot(kind='barh',color = 'skyblue')

#adiciona titulos e labels
plt.title('Top 10 produtos mais vendidos', fontsize = 16)
plt.xlabel('Quantidade vendida: ', fontsize = 12)
plt.ylabel('Produto', fontsize = 12)

#exibir gráfico
plt.tight_layout()
plt.show()

#faturamento mensal em resposta a segunda regra de negócio
print("--------------------------")
print("Faturamento Mensal!!!")
#criação coluna mês
df_vendas['Mês'] = df_vendas['Data_Pedido'].dt.to_period('M')

#agrupar por mês e somar o faturamento
faturamento_mensal = df_vendas.groupby('Mês')['Faturamento'].sum()

#convertendo índice para string para facilitar a plotagem do gráfico
faturamento_mensal.index = faturamento_mensal.index.strftime('%Y-%m')

#duas casas decimais
faturamento_mensal.map('R${:,.2f}'.format)

#criando uma nova figura com o tamanho de 12 por 6 polegadas
plt.figure(figsize=(12,6))

#plota os dados de faturamento mensal em formato de linha
faturamento_mensal.plot(kind="line",marker = 'o', linestyle = '-', color = 'green')

#define título do grafico com fonte e tamanho 16
plt.title('Evolução do faturamento Mensal', fontsize=16)

#define o rotulo do eixo x
plt.xlabel('Mês', fontsize = 12)

#define o o rotulo y
plt.ylabel('Faturamento (R$)', fontsize = 12)

#rotaciona os valores do eixo x em 45 graus para melhor visualização
plt.xticks(rotation = 45)

#adiciona uma grade com estilo tracejado e linhas finais
plt.grid(True, which= 'both', linestyle = '--', linewidth = 0.5)

plt.tight_layout()
plt.show()

#vendas por estado
("---------------------------------------------")
print('Vendas por Estado')

#agrupa por Estado e soma o faturamento
vendas_estado = df_vendas.groupby('Estado')['Faturamento'].sum().sort_values(ascending=False)

#formtar para duas casas decimais
vendas_estado.map('R${:,.2f}'.format)
#link site

#criando uma figura com tamanho 12 por 7
plt.figure(figsize=(12,7))

#plota os dados de faturamento por Estado em formato de barras 
vendas_estado.plot(kind='bar',color = sns.color_palette("husl",7))

#define o titulo do gráfico com fonte e tamanho 16
plt.title("Faturamento por Estado", fontsize=16)

#define o rotulo do eixo x.
plt.xlabel('Estado', fontsize = 12)

#define o rótulo do eixo y
plt.ylabel('Faturamento (R$)', fontsize=12)

#mantem o rotulo do eixo x na horizontal sem rotação
plt.xticks(rotation = 0)

#ajusta os elementos do gráfico
plt.tight_layout()
#exibe o gráfico
plt.show()

print('-----------------------------------')
print('Faturamento total por categoria')

#agrupa por categoria, soma o faturamento e formata como moeda
faturamento_categoria = df_vendas.groupby('Categoria')['Faturamento'].sum().sort_values(ascending=False)

faturamento_categoria.map('R${:,.2f}'.format)

#importa a função funcformat
from matplotlib.ticker import FuncFormatter

print('-----------------------------------')
print('Faturamento total por categoria')

# Agrupa por categoria, soma o faturamento e formata como moeda
faturamento_categoria = df_vendas.groupby('Categoria')['Faturamento'].sum().sort_values(ascending=False)

faturamento_categoria.map('R${:,.2f}'.format)

# Ordena os dados para o gráfico ficar mais fácil de ler
faturamento_ordenado = faturamento_categoria.sort_values(ascending=False)

# Cria a figura e os eixos corretamente (com 'subplots' no plural)
fig, ax = plt.subplots(figsize=(12,7))

# Criando função para formatar os valores em milhares
def formato_milhares(y, pos):
    return f'R${y/1000:,.0f}k'

# Cria o objeto formatador e aplica ao eixo Y
formatter = FuncFormatter(formato_milhares)
ax.yaxis.set_major_formatter(formatter)

# Plota os dados
faturamento_ordenado.plot(kind="bar", ax=ax, color=sns.color_palette("viridis", len(faturamento_ordenado)))

# Adiciona título e labels
ax.set_title('Faturamento por Categoria', fontsize=16)
ax.set_xlabel('Categoria', fontsize=12)
ax.set_ylabel('Faturamento (R$)', fontsize=12)

# Ajusta a rotação do rótulo do eixo X
plt.xticks(rotation=45, ha='right')

# Ajusta o layout para evitar cortes
plt.tight_layout()

# Exibe o gráfico
plt.show()