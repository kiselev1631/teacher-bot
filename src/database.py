import sqlite3
import os
from typing import List, Tuple, Optional

class Database:
    def __init__(self, db_path: str = "database/tests.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.init_db()

    def init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            # Таблица преподавателей
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS teachers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    telegram_id INTEGER UNIQUE NOT NULL,
                    name TEXT NOT NULL,
                    email TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            # Таблица тестов
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS tests (
                    id TEXT PRIMARY KEY,
                    password TEXT NOT NULL,
                    title TEXT NOT NULL,
                    teacher_id INTEGER NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (teacher_id) REFERENCES teachers (id)
                )
            ''')
            # Таблица вопросов
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS questions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    test_id TEXT NOT NULL,
                    question_text TEXT NOT NULL,
                    option_a TEXT NOT NULL,
                    option_b TEXT NOT NULL,
                    option_c TEXT NOT NULL,
                    option_d TEXT NOT NULL,
                    correct_answer TEXT NOT NULL,
                    points INTEGER DEFAULT 1,
                    FOREIGN KEY (test_id) REFERENCES tests (id)
                )
            ''')
            # Таблица студентов
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    telegram_id INTEGER UNIQUE NOT NULL,
                    name TEXT NOT NULL,
                    group_name TEXT NOT NULL
                )
            ''')
            # Таблица результатов
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id INTEGER NOT NULL,
                    test_id TEXT NOT NULL,
                    score INTEGER NOT NULL,
                    total_points INTEGER NOT NULL,
                    completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (student_id) REFERENCES students (id),
                    FOREIGN KEY (test_id) REFERENCES tests (id)
                )
            ''')
            conn.commit()

    def add_teacher(self, telegram_id: int, name: str, email: str = None) -> int:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT OR REPLACE INTO teachers (telegram_id, name, email) VALUES (?, ?, ?)",
                (telegram_id, name, email)
            )
            conn.commit()
            return cursor.lastrowid

    def get_teacher_by_telegram_id(self, telegram_id: int) -> Optional[Tuple]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM teachers WHERE telegram_id = ?", (telegram_id,))
            return cursor.fetchone()

    def get_teacher_tests(self, teacher_id: int) -> List[Tuple]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM tests WHERE teacher_id = ?", (teacher_id,))
            return cursor.fetchall()

    def create_test(self, test_id: str, password: str, title: str, teacher_id: int) -> bool:
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO tests (id, password, title, teacher_id) VALUES (?, ?, ?, ?)",
                    (test_id, password, title, teacher_id)
                )
                conn.commit()
                return True
        except sqlite3.IntegrityError:
            return False

    def add_question(self, test_id: str, question_text: str, options: List[str], correct_answer: str, points: int = 1) -> bool:
        if len(options) != 4:
            return False
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO questions (test_id, question_text, option_a, option_b, option_c, option_d, correct_answer, points) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                    (test_id, question_text, options[0], options[1], options[2], options[3], correct_answer, points)
                )
                conn.commit()
                return True
        except Exception:
            return False

    def get_test_questions(self, test_id: str) -> List[Tuple]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM questions WHERE test_id = ?", (test_id,))
            return cursor.fetchall()

    def verify_test_access(self, test_id: str, password: str) -> bool:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM tests WHERE id = ? AND password = ?", (test_id, password))
            return cursor.fetchone() is not None

    def add_student(self, telegram_id: int, name: str, group_name: str) -> int:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT OR REPLACE INTO students (telegram_id, name, group_name) VALUES (?, ?, ?)",
                (telegram_id, name, group_name)
            )
            conn.commit()
            return cursor.lastrowid

    def save_result(self, student_id: int, test_id: str, score: int, total_points: int):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO results (student_id, test_id, score, total_points) VALUES (?, ?, ?, ?)",
                (student_id, test_id, score, total_points)
            )
            conn.commit()

    def get_student_results(self, student_id: int) -> List[Tuple]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM results WHERE student_id = ?", (student_id,))
            return cursor.fetchall()

    def get_test_results(self, test_id: str) -> List[Tuple]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM results WHERE test_id = ?", (test_id,))
            return cursor.fetchall()