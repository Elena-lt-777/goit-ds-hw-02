from datetime import datetime
import faker
from random import randint, choice
import sqlite3

NUMBER_USERS = 40
NUMBER_STATUS = 3
NUMBER_TASKS = 25

def generate_fake_data(number_users, number_status, number_tasks) -> tuple():
    fake_users = []# тут зберігатимемо користувачів
    fake_status = ['new', 'in progress', 'completed'] # статус зі списка
    fake_tasks = []# тут зберігатимемо задачі

    fake_data = faker.Faker("uk_UA")

# Створимо набір користувачів та email у кількості number_users
    for _ in range(number_users):
        users = {
            "fullname": fake_data.name(),
            "email": fake_data.unique.email()
        }
        fake_users.append(users)


# Генеруємо задачі
    for _ in range(number_tasks):
        task = {
            "title": fake_data.sentence(nb_words=2),
            "description": fake_data.text(max_nb_chars=30),
        }
        fake_tasks.append(task)

    return fake_users, fake_status, fake_tasks



def prepare_data(users, status, tasks) -> tuple():
    for_users = [] # Готуємо список користувачів
    for user in users:
        for_users.append((user["fullname"], user["email"]))

    for_status = [(s,) for s in status]

    for_tasks = [] # для завдань
    for task in tasks:
        for_tasks.append((
            task['title'],
            task['description'],
            randint(1, NUMBER_STATUS),  # status_id
            randint(1, NUMBER_USERS)    # user_id
        ))

    return for_users, for_status, for_tasks


def insert_data_to_db(users, status, tasks) -> None:

    with sqlite3.connect('tasks_database.db') as con:
        cur = con.cursor()

        sql_to_users = """INSERT INTO users(fullname, email)
                               VALUES (?, ?)"""
        cur.executemany(sql_to_users, users)

        sql_to_status = """INSERT INTO status(name)
                               VALUES (?)"""
        cur.executemany(sql_to_status, status)


        sql_to_tasks = """INSERT INTO tasks(title, description, status_id, user_id)
                              VALUES (?, ?, ?, ?)"""
        cur.executemany(sql_to_tasks, tasks)

        con.commit()

if __name__ == "__main__":
    users, status, tasks = prepare_data(*generate_fake_data(NUMBER_USERS, NUMBER_STATUS, NUMBER_TASKS))
    insert_data_to_db(users, status, tasks)
    print(users)
    print(status)
    print(tasks)


