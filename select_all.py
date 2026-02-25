import sqlite3
    
def execute_query(sql: str):
    with sqlite3.connect('tasks_database.db') as con:
        cur = con.cursor()
        cur.execute(sql)
        
        if cur.description:   
            return cur.fetchall()
        else:
            con.commit()
            return "Запит виконано успішно"

# Отримати всі завдання певного користувача
sql_1 = """
SELECT title 
FROM tasks
WHERE user_id = 14;
"""
print(execute_query(sql_1))

# Вибрати завдання за певним статусом
sql_2 = """
SELECT title
FROM tasks
WHERE status_id = (
SELECT id
FROM status
WHERE name = 'new');
"""
print(execute_query(sql_2))

# Оновити статус конкретного завдання
sql_3 = """
UPDATE tasks 
SET status_id = (
SELECT id
FROM status
WHERE name = 'in progress' )
WHERE id = 9;
"""
print(execute_query(sql_3))

# Отримати список користувачів, які не мають жодного завдання
sql_4 = """
SELECT fullname
FROM users
WHERE id NOT IN (
    SELECT user_id
    FROM tasks );
"""
print(execute_query(sql_4))

# Додати нове завдання для конкретного користувача
sql_5 = """
INSERT INTO tasks (title, description, status_id, user_id)
VALUES ('Рухатися', 'Багато робити', 1, 20)
"""
print(execute_query(sql_5))

# Отримати всі завдання, які ще не завершено
sql_6 = """
SELECT title
FROM tasks
WHERE status_id IN (
SELECT id
FROM status
WHERE name IN ('new', 'in progress'))
"""
print(execute_query(sql_6))

# Видалити конкретне завдання
sql_7 = """
DELETE FROM tasks WHERE id = 7;
"""
print(execute_query(sql_7))

# Знайти користувачів з певною електронною поштою
sql_8 = """
SELECT fullname
FROM users
WHERE email LIKE '%org%';
"""
print(execute_query(sql_8))

# Оновити ім'я користувача
sql_9 = """
UPDATE users 
SET fullname = 'пані Яна Скорик' 
WHERE fullname = 'Яна Скорик';
"""
print(execute_query(sql_9))

# Отримати кількість завдань для кожного статусу
sql_10 = """
SELECT COUNT(status_id) as total_tasks, status_id
FROM tasks
GROUP BY status_id;
"""
print(execute_query(sql_10))

# Отримати завдання, які призначені користувачам з певною доменною частиною електронної пошти
sql_11 = """
SELECT t.title 
FROM tasks as t
JOIN users AS u ON t.user_id = u.id 
WHERE u.email LIKE '%@example.com';
"""
print(execute_query(sql_11))

# Отримати список завдань, що не мають опису
sql_12 = """
SELECT title
FROM tasks
WHERE description IS NULL
   OR description = '';
"""
print(execute_query(sql_12))

# Вибрати користувачів та їхні завдання, які є у статусі 'in progress'
sql_13 = """
SELECT t.title, u.fullname 
FROM tasks as t
INNER JOIN users AS u ON t.user_id = u.id 
INNER JOIN status AS s ON t.status_id = s.id
WHERE s.name = 'in progress'
"""
print(execute_query(sql_13))

# Отримати користувачів та кількість їхніх завдань
sql_14 = """
SELECT u.fullname, COUNT(t.id) AS total_tasks
FROM users AS u
LEFT JOIN tasks AS t ON u.id = t.user_id
GROUP BY u.id, u.fullname;
"""
print(execute_query(sql_14))