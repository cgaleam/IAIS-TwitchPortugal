import networkx as nx
import pandas as pd

G = nx.read_gml('data/dolphins.gml')

nodes = pd.DataFrame(G.nodes(data=True))
nodes.columns = ['id', 'attributes']
nodes.to_csv('nodes.csv', index=False)

edges = nx.to_pandas_edgelist(G)
edges.to_csv('edges.csv', index=False)
