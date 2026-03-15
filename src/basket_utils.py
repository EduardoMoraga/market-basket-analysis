"""
Utilidades para Market Basket Analysis
Funciones reutilizables para preprocesamiento y visualización de reglas de asociación.
"""

import pandas as pd
import numpy as np
from mlxtend.frequent_patterns import apriori, fpgrowth, association_rules
from mlxtend.preprocessing import TransactionEncoder
import networkx as nx
import matplotlib.pyplot as plt


def load_transactions(filepath: str, member_col: str = 'Member_number',
                      item_col: str = 'itemDescription') -> list:
    """Carga un CSV y retorna lista de transacciones agrupadas por miembro."""
    df = pd.read_csv(filepath)
    transactions = df.groupby(member_col)[item_col].apply(list).values.tolist()
    return transactions


def encode_transactions(transactions: list) -> pd.DataFrame:
    """Convierte lista de transacciones a DataFrame one-hot encoded."""
    te = TransactionEncoder()
    te_array = te.fit(transactions).transform(transactions)
    return pd.DataFrame(te_array, columns=te.columns_)


def get_rules(basket_df: pd.DataFrame, min_support: float = 0.05,
              min_lift: float = 1.0, algorithm: str = 'fpgrowth') -> pd.DataFrame:
    """Extrae reglas de asociación usando Apriori o FP-Growth."""
    algo_fn = fpgrowth if algorithm == 'fpgrowth' else apriori
    frequent = algo_fn(basket_df, min_support=min_support, use_colnames=True)
    rules = association_rules(frequent, metric='lift', min_threshold=min_lift)
    rules['antecedents_str'] = rules['antecedents'].apply(lambda x: ', '.join(sorted(x)))
    rules['consequents_str'] = rules['consequents'].apply(lambda x: ', '.join(sorted(x)))
    return rules.sort_values('lift', ascending=False)


def plot_network(rules: pd.DataFrame, top_n: int = 30, min_lift: float = 1.1,
                 save_path: str = None):
    """Genera un grafo de red de las reglas de asociación."""
    fig, ax = plt.subplots(figsize=(14, 10))
    G = nx.DiGraph()

    filtered = rules[rules['lift'] > min_lift].head(top_n)
    for _, row in filtered.iterrows():
        for ant in row['antecedents']:
            for con in row['consequents']:
                G.add_edge(ant, con, weight=row['lift'])

    pos = nx.spring_layout(G, k=2, seed=42)
    edge_weights = [G[u][v]['weight'] * 1.5 for u, v in G.edges()]
    node_sizes = [G.degree(n) * 400 + 500 for n in G.nodes()]

    nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color='#2196F3', alpha=0.7, ax=ax)
    nx.draw_networkx_edges(G, pos, width=edge_weights, alpha=0.5, edge_color='gray',
                           arrows=True, arrowsize=15, ax=ax)
    nx.draw_networkx_labels(G, pos, font_size=9, font_weight='bold', ax=ax)
    ax.set_title('Product Association Network', fontsize=13, fontweight='bold')
    ax.axis('off')
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()
