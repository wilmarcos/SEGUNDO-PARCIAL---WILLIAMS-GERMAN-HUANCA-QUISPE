import sqlite3

conn = sqlite3.connect('medicontrol.db')
cursor = conn.cursor()

# Obtener tabla maestra
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print('=== TABLAS EN LA BD ===')
for table in tables:
    print(f'  - {table[0]}')

# Verificar esquema
print('\n=== ESQUEMA DE TABLAS ===')
for table in tables:
    print(f'\n{table[0]}:')
    cursor.execute(f'PRAGMA table_info({table[0]})')
    columns = cursor.fetchall()
    for col in columns:
        print(f'  {col[1]} ({col[2]})')

# Contar registros
print('\n=== CANTIDAD DE REGISTROS ===')
for table in tables:
    cursor.execute(f'SELECT COUNT(*) FROM {table[0]}')
    count = cursor.fetchone()[0]
    print(f'  {table[0]}: {count} registros')

# Verificar integridad
cursor.execute('PRAGMA integrity_check')
result = cursor.fetchone()[0]
print(f'\n=== INTEGRIDAD DE BD ===')
print(f'  {result}')

conn.close()
