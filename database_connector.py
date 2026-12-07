import sqlite3


def create_connection():
    return sqlite3.connect('data.db')


def create_db_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT NOT NULL DEFAULT 'new',
            priority TEXT NOT NULL DEFAULT 'medium',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()

# CREATE — додавання запису
def insert_item(data):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO tasks (title, description, status, priority)
        VALUES (?, ?, ?, ?)
    ''', data)

    conn.commit()
    conn.close()


# READ ALL — отримання всіх записів
def get_all_items():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    items = cursor.fetchall()

    conn.close()
    return items


# READ ONE — отримання одного запису за ID
def get_item_by_id(item_id):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id = ?", (item_id,))
    item = cursor.fetchone()

    conn.close()
    return item


# UPDATE — оновлення запису
def update_item(item_id, new_data):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute('''
        UPDATE tasks
        SET title = ?, description = ?, status = ?, priority = ?
        WHERE id = ?
    ''', (*new_data, item_id))

    conn.commit()
    conn.close()


# DELETE — видалення запису
def delete_item(item_id):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (item_id,))

    conn.commit()
    conn.close()