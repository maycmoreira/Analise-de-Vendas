import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

class AnaliseVendas:
    def __init__(self, caminho_arquivo):
        self.df = pd.read_csv(caminho_arquivo)
        self.df['data'] = pd.to_datetime(self.df['data'])
        
    def resumo_estatistico(self):
        """Retorna estatísticas básicas do dataset"""
        print("=== RESUMO ESTATÍSTICO ===")
        print(f"Período: {self.df['data'].min().date()} a {self.df['data'].max().date()}")
        print(f"Total de vendas: R$ {self.df['valor_total'].sum():,.2f}")
        print(f"Quantidade total vendida: {self.df['quantidade'].sum()} unidades")
        print(f"Ticket médio: R$ {self.df['valor_total'].mean():.2f}")
        print(f"Número de vendedores: {self.df['vendedor'].nunique()}")
        print(f"Produtos vendidos: {', '.join(self.df['produto'].unique())}")
        
    def vendas_por_produto(self):
        """Análise de vendas por produto"""
        vendas_produto = self.df.groupby('produto').agg({
            'valor_total': 'sum',
            'quantidade': 'sum'
        }).sort_values('valor_total', ascending=False)
        
        print("\n=== VENDAS POR PRODUTO ===")
        for produto, dados in vendas_produto.iterrows():
            print(f"{produto}: R$ {dados['valor_total']:,.2f} ({dados['quantidade']} unidades)")
            
        return vendas_produto
    
    def vendas_por_vendedor(self):
        """Análise de desempenho por vendedor"""
        vendas_vendedor = self.df.groupby('vendedor').agg({
            'valor_total': 'sum',
            'quantidade': 'sum'
        }).sort_values('valor_total', ascending=False)
        
        print("\n=== VENDAS POR VENDEDOR ===")
        for vendedor, dados in vendas_vendedor.iterrows():
            print(f"{vendedor}: R$ {dados['valor_total']:,.2f}")
            
        return vendas_vendedor
    
    def vendas_por_regiao(self):
        """Análise de vendas por região"""
        vendas_regiao = self.df.groupby('regiao').agg({
            'valor_total': 'sum',
            'quantidade': 'sum'
        }).sort_values('valor_total', ascending=False)
        
        print("\n=== VENDAS POR REGIÃO ===")
        for regiao, dados in vendas_regiao.iterrows():
            print(f"{regiao}: R$ {dados['valor_total']:,.2f}")
            
        return vendas_regiao
    
    def evolucao_diaria(self):
        """Evolução das vendas ao longo do tempo"""
        evolucao = self.df.groupby('data').agg({
            'valor_total': 'sum',
            'quantidade': 'sum'
        })
        
        print("\n=== EVOLUÇÃO DIÁRIA ===")
        for data, dados in evolucao.iterrows():
            print(f"{data.date()}: R$ {dados['valor_total']:,.2f}")
            
        return evolucao
    
    def criar_visualizacoes(self):
        """Cria visualizações dos dados"""
        plt.style.use('default')
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
        
        # Vendas por produto
        vendas_produto = self.vendas_por_produto()
        ax1.bar(vendas_produto.index, vendas_produto['valor_total'], color='skyblue')
        ax1.set_title('Vendas por Produto')
        ax1.set_ylabel('Valor Total (R$)')
        ax1.tick_params(axis='x', rotation=45)
        
        # Vendas por vendedor
        vendas_vendedor = self.vendas_por_vendedor()
        ax2.bar(vendas_vendedor.index, vendas_vendedor['valor_total'], color='lightgreen')
        ax2.set_title('Vendas por Vendedor')
        ax2.set_ylabel('Valor Total (R$)')
        ax2.tick_params(axis='x', rotation=45)
        
        # Vendas por região
        vendas_regiao = self.vendas_por_regiao()
        ax3.pie(vendas_regiao['valor_total'], labels=vendas_regiao.index, autopct='%1.1f%%')
        ax3.set_title('Vendas por Região')
        
        # Evolução temporal
        evolucao = self.evolucao_diaria()
        ax4.plot(evolucao.index, evolucao['valor_total'], marker='o', color='orange')
        ax4.set_title('Evolução Diária das Vendas')
        ax4.set_ylabel('Valor Total (R$)')
        ax4.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.savefig('analise_vendas.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("\n📊 Gráficos salvos como 'analise_vendas.png'")

# Execução principal
if __name__ == "__main__":
    # Análise dos dados
    analise = AnaliseVendas('data/vendas.csv')
    
    # Gera relatórios
    analise.resumo_estatistico()
    analise.vendas_por_produto()
    analise.vendas_por_vendedor()
    analise.vendas_por_regiao()
    analise.evolucao_diaria()
    
    # Cria visualizações
    analise.criar_visualizacoes()