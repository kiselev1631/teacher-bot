from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import sys
import os

# Добавляем путь к src для импорта database
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
from database import Database

app = Flask(__name__)

# Настройки для production
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')
app.config['DEBUG'] = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'

CORS(app)
db = Database()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/teacher')
def teacher():
    return render_template('teacher.html')

@app.route('/student')
def student():
    return render_template('student.html')

# API для преподавателей
@app.route('/api/register_teacher', methods=['POST'])
def register_teacher():
    data = request.json
    telegram_id = data.get('telegram_id')
    name = data.get('name')
    email = data.get('email')

    if not all([telegram_id, name]):
        return jsonify({'error': 'Некорректные данные'}), 400

    teacher_id = db.add_teacher(telegram_id, name, email)
    return jsonify({'teacher_id': teacher_id})

@app.route('/api/get_teacher_tests/<int:teacher_id>', methods=['GET'])
def get_teacher_tests(teacher_id):
    tests = db.get_teacher_tests(teacher_id)
    return jsonify(tests)

@app.route('/api/create_test', methods=['POST'])
def create_test():
    data = request.json
    title = data.get('title')
    teacher_id = data.get('teacher_id')

    if not all([title, teacher_id]):
        return jsonify({'error': 'Название теста и ID преподавателя обязательны'}), 400

    # Генерация ID и пароля
    import random
    import string
    test_id = ''.join(random.choices(string.ascii_letters + string.digits, k=4))
    password = ''.join(random.choices(string.ascii_letters + string.digits, k=4))

    if db.create_test(test_id, password, title, teacher_id):
        return jsonify({'test_id': test_id, 'password': password})
    else:
        return jsonify({'error': 'Ошибка создания теста'}), 500

@app.route('/api/add_question', methods=['POST'])
def add_question():
    data = request.json
    test_id = data.get('test_id')
    question_text = data.get('question_text')
    options = data.get('options', [])
    correct_answer = data.get('correct_answer')
    points = data.get('points', 1)

    if not all([test_id, question_text, len(options) == 4, correct_answer]):
        return jsonify({'error': 'Некорректные данные'}), 400

    if db.add_question(test_id, question_text, options, correct_answer, points):
        return jsonify({'success': True})
    else:
        return jsonify({'error': 'Ошибка добавления вопроса'}), 500

@app.route('/api/get_test_results/<test_id>', methods=['GET'])
def get_test_results(test_id):
    results = db.get_test_results(test_id)
    return jsonify(results)

# API для студентов
@app.route('/api/verify_test', methods=['POST'])
def verify_test():
    data = request.json
    test_id = data.get('test_id')
    password = data.get('password')

    if db.verify_test_access(test_id, password):
        return jsonify({'valid': True})
    else:
        return jsonify({'valid': False}), 401

@app.route('/api/get_questions/<test_id>', methods=['GET'])
def get_questions(test_id):
    questions = db.get_test_questions(test_id)
    # Преобразуем в формат для фронтенда
    formatted_questions = []
    for q in questions:
        formatted_questions.append({
            'id': q[0],
            'question_text': q[2],
            'options': [q[3], q[4], q[5], q[6]],
            'correct_answer': q[7],
            'points': q[8]
        })
    return jsonify(formatted_questions)

@app.route('/api/submit_result', methods=['POST'])
def submit_result():
    data = request.json
    student_id = data.get('student_id')
    test_id = data.get('test_id')
    score = data.get('score')
    total_points = data.get('total_points')

    if not all([student_id, test_id, score is not None, total_points]):
        return jsonify({'error': 'Некорректные данные'}), 400

    db.save_result(student_id, test_id, score, total_points)
    return jsonify({'success': True})

@app.route('/api/register_student', methods=['POST'])
def register_student():
    data = request.json
    telegram_id = data.get('telegram_id')
    name = data.get('name')
    group_name = data.get('group_name')

    if not all([telegram_id, name, group_name]):
        return jsonify({'error': 'Некорректные данные'}), 400

    student_id = db.add_student(telegram_id, name, group_name)
    return jsonify({'student_id': student_id})

if __name__ == '__main__':
    # Для локальной разработки
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))