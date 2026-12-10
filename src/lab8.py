import sqlite3

def main():
    # Підключення до бази даних (файл cinema.db створиться автоматично)
    conn = None
    try:
        conn = sqlite3.connect('cinema.db')
        conn.set_trace_callback(print) # Виводить SQL-запити в термінал
        print("Database connected successfully")

        cur = conn.cursor()

        # 1. Створення таблиці films (Варіант 3)
        create_table_query = """
            CREATE TABLE IF NOT EXISTS films (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                genre TEXT NOT NULL,
                duration INTEGER NOT NULL
            );
        """
        cur.execute(create_table_query)
        conn.commit()
        print("Table 'films' created successfully.")

        # 2. Вставка 5 рядків даних
        insert_query = "INSERT INTO films (title, genre, duration) VALUES (?, ?, ?);"
        films_data = [
            ("Початок", "Фантастика", 148),
            ("Темний лицар", "Бойовик", 152),
            ("Інтерстеллар", "Фантастика", 169),
            ("Кримінальне чтиво", "Кримінал", 154),
            ("Форрест Гамп", "Драма", 142),
        ]
        cur.executemany(insert_query, films_data)
        conn.commit()
        print(f"{cur.rowcount} records inserted successfully.")

        # 3. Оновлення даних (змінюємо жанр фільму "Початок")
        update_query = "UPDATE films SET genre = 'Sci-Fi' WHERE title = 'Початок';"
        cur.execute(update_query)
        conn.commit()
        print(f"{cur.rowcount} record(s) updated successfully.")

        # 4. Видалення даних (видаляємо найкоротший фільм)
        delete_query = "DELETE FROM films WHERE duration = (SELECT MIN(duration) FROM films);"
        cur.execute(delete_query)
        conn.commit()
        print(f"{cur.rowcount} record(s) deleted successfully.")

        # 5. Вибірка даних (сортування за тривалістю)
        select_query = "SELECT * FROM films ORDER BY duration ASC;"
        cur.execute(select_query)
        records = cur.fetchall()

        print("\n--- Film Records ---")
        for record in records:
            print(
                f"ID: {record[0]}, Title: {record[1]}, Genre: {record[2]},"
                f" Duration: {record[3]} min"
            )
        print("-----------------------\n")

        cur.close()

    except sqlite3.Error as error:
        print(f"Error while working with SQLite: {error}")

    finally:
        if conn is not None:
            conn.close()
            print("Database connection closed.")


if __name__ == "__main__":
    main()