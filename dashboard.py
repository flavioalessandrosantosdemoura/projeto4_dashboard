import pandas as pd
import plotly.express as px

df = pd.read_csv("sales.csv")

fig = px.bar(df, x="product", y="quantity", title="Vendas por Produto")
fig.show()
