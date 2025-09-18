import json
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


with open('dados.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
feeds = data['feeds']
df = pd.DataFrame(feeds)
df = df.rename(columns={'field1': 'umidade', 'field2': 'temperatura'})
df['created_at'] = pd.to_datetime(df['created_at'])
df['umidade'] = pd.to_numeric(df['umidade'])
df['temperatura'] = pd.to_numeric(df['temperatura'])

df['umidade'] = df['umidade'] / 10.0
df['temperatura'] = df['temperatura'] / 10.0

df = df[['created_at', 'umidade', 'temperatura']]

print("Dados carregados. Gerando gráficos com eixos de tempo detalhados...")

# Gráfico 1: Umidade ao longo do tempo (DETALHADO)
fig, ax = plt.subplots(figsize=(15, 7)) # Gráfico mais largo para melhor visualização
ax.plot(df['created_at'], df['umidade'], marker='.', linestyle='-', color='b', label='Umidade')
ax.set_title('Dashboard Detalhado de Umidade (50 Minutos)', fontsize=16)
ax.set_xlabel('Horário da Medição', fontsize=12)
ax.set_ylabel('Umidade (%)', fontsize=12)
ax.legend()
ax.grid(True, which='both')

# --- CONFIGURAÇÃO PRECISA DO EIXO DE TEMPO ---
# Formato: Hora:Minuto:Segundo
ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M:%S'))
ax.xaxis.set_major_locator(mdates.MinuteLocator(interval=10))
ax.xaxis.set_minor_locator(mdates.MinuteLocator(interval=2))
fig.autofmt_xdate()

plt.tight_layout()
plt.savefig('dashboard_umidade_detalhado.png')
plt.close()
print("Dashboard de umidade detalhado salvo como 'dashboard_umidade_detalhado.png'")


# Gráfico 2: Temperatura ao longo do tempo (DETALHADO)
fig, ax = plt.subplots(figsize=(15, 7)) # Gráfico mais largo
ax.plot(df['created_at'], df['temperatura'], marker='.', linestyle='-', color='r', label='Temperatura')
ax.set_title('Dashboard Detalhado de Temperatura (50 Minutos)', fontsize=16)
ax.set_xlabel('Horário da Medição', fontsize=12)
ax.set_ylabel('Temperatura (°C)', fontsize=12)
ax.legend()
ax.grid(True, which='both')

# --- CONFIGURAÇÃO PRECISA DO EIXO DE TEMPO ---
ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M:%S'))
ax.xaxis.set_major_locator(mdates.MinuteLocator(interval=10))
ax.xaxis.set_minor_locator(mdates.MinuteLocator(interval=2))
fig.autofmt_xdate()

plt.tight_layout()
plt.savefig('dashboard_temperatura_detalhado.png')
plt.close()
print("Dashboard de temperatura detalhado salvo como 'dashboard_temperatura_detalhado.png'")


# Gráfico 3: Relação entre Temperatura e Umidade
fig, ax = plt.subplots(figsize=(10, 8))
scatter = ax.scatter(df['temperatura'], df['umidade'], c=df['created_at'].astype(int), cmap='viridis', alpha=0.7)
ax.set_title('Dashboard da Relação Temperatura vs. Umidade', fontsize=16)
ax.set_xlabel('Temperatura (°C)', fontsize=12)
ax.set_ylabel('Umidade (%)', fontsize=12)
cbar = plt.colorbar(scatter)
cbar.set_label('Tempo (em ordem cronológica)', fontsize=12)
ax.grid(True)
plt.tight_layout()
plt.savefig('dashboard_relacao_temp_umidade.png')
plt.close()
print("Dashboard de relação salvo como 'dashboard_relacao_temp_umidade.png'")


# Salvar os dados processados em um arquivo CSV
df.to_csv('dados_processados.csv', index=False, float_format='%.2f')

print("\nProcesso finalizado! Novos gráficos detalhados foram gerados.")