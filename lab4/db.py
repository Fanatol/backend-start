import sqlite3

conn = sqlite3.connect('lab4.db')
cursor = conn.cursor()
cursor.execute('PRAGMA foreign_keys = ON;')

with open('init_db.sql', encoding='utf-8') as f:
    conn.executescript(f.read())
print('База пересоздана из init_db.sql')

# ============ SELECT * — все записи ============
print('\n--- Все пользователи ---')
cursor.execute('SELECT * FROM users')
for row in cursor.fetchall():
    print(row)

# ============ SELECT с WHERE — фильтрация ============
print('\n--- Пользователи старше 30 ---')
cursor.execute('SELECT * FROM users WHERE age > ? ', (30,))
for row in cursor.fetchall():
    print(row)

# ============ UPDATE — обновление ============
print('\n--- UPDATE: меняем город пользователя id=5 ---')
cursor.execute('UPDATE users SET city = ? WHERE id = ?', ('Казань', 5))
print(f'Обновлено строк: {cursor.rowcount}')

# ============ DELETE — удаление ============
print('\n--- DELETE: удаляем пользователя id=4 ---')
cursor.execute('DELETE FROM users WHERE id = ?', (4,))
print(f'Удалено строк: {cursor.rowcount}')

# ============ ORDER BY — сортировка ============
print('\n--- Сортировка по имени (ASC) ---')
cursor.execute('SELECT * FROM users ORDER BY name ASC')
for row in cursor.fetchall():
    print(row)

print('\n--- Сортировка по возрасту (DESC) ---')
cursor.execute('SELECT * FROM users ORDER BY age DESC')
for row in cursor.fetchall():
    print(row)

# ============ LIMIT / OFFSET — пагинация ============
print('\n--- Страница 1 (LIMIT 4 OFFSET 0) ---')
cursor.execute('SELECT * FROM users LIMIT 4 OFFSET 0')
for row in cursor.fetchall():
    print(row)

print('\n--- Страница 2 (LIMIT 4 OFFSET 4) ---')
cursor.execute('SELECT * FROM users LIMIT 4 OFFSET 4')
for row in cursor.fetchall():
    print(row)

# ============ LIKE — поиск по подстроке ============
print("\n--- LIKE: имя содержит 'р' ---")
cursor.execute('SELECT * FROM users WHERE name LIKE ?', ('%р%',))
for row in cursor.fetchall():
    print(row)

# ============ BETWEEN — диапазон ============
print('\n--- BETWEEN: возраст от 25 до 45 ---')
cursor.execute('SELECT * FROM users WHERE age BETWEEN ? AND ?', (25, 45))
for row in cursor.fetchall():
    print(row)

# ============ IN — список значений ============
print('\n--- IN: город Москва или Казань ---')
cursor.execute('SELECT * FROM users WHERE city IN (?, ?)', ('Москва', 'Казань'))
for row in cursor.fetchall():
    print(row)

# ============ Агрегатные функции ============
print('\n--- Статистика по возрасту ---')
cursor.execute("""
SELECT COUNT(*) as total,
       SUM(age) as sum_age,
       AVG(age) as avg_age,
       MAX(age) as max_age,
       MIN(age) as min_age
FROM users
""")
print(cursor.fetchone())

# ============ GROUP BY ============
print('\n--- COUNT по городам ---')
cursor.execute('SELECT city, COUNT(*) as cnt FROM users GROUP BY city')
for row in cursor.fetchall():
    print(row)

# ============ INNER JOIN ============
print('\n--- INNER JOIN: пользователи и компании ---')
cursor.execute("""
SELECT users.name, users.city, companies.name as company
FROM users
INNER JOIN companies ON users.company_id = companies.id
""")
for row in cursor.fetchall():
    print(row)

# ============ LEFT JOIN ============
print('\n--- LEFT JOIN: все пользователи, даже без компании ---')
cursor.execute("""
SELECT users.name, companies.name as company
FROM users
LEFT JOIN companies ON users.company_id = companies.id
""")
for row in cursor.fetchall():
    print(row)

# ============ GROUP BY + HAVING ============
print('\n--- Компании, где больше 1 сотрудника (HAVING) ---')
cursor.execute("""
SELECT companies.name, COUNT(users.id) as employees
FROM companies
LEFT JOIN users ON users.company_id = companies.id
GROUP BY companies.id, companies.name
HAVING COUNT(users.id) > 1
""")
for row in cursor.fetchall():
    print(row)

# ============ Подзапрос ============
print('\n--- Подзапрос: возраст выше среднего ---')
cursor.execute("""
SELECT name, age FROM users
WHERE age > (SELECT AVG(age) FROM users)
""")
for row in cursor.fetchall():
    print(row)


# ============ Транзакция ============
print('\n--- Транзакция: ROLLBACK ---')
cursor.execute(
    'INSERT INTO users (name, email, age, city) VALUES (?, ?, ?, ?)',
    ('Тестовый', 'test@test.ru', 30, 'Тверь'),
)
print('Вставлен тестовый пользователь')
conn.rollback()  # откат — вставка отменяется
cursor.execute('SELECT COUNT(*) FROM users')
print(f'Пользователей после отката: {cursor.fetchone()[0]}')

# ============ Индекс ============
print('\n--- CREATE INDEX ---')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_users_name ON users(name)')
cursor.execute("SELECT name FROM sqlite_master WHERE type = 'index'")
for row in cursor.fetchall():
    print(row)

conn.commit()
conn.close()
print('\nГотово: соединение закрыто')
