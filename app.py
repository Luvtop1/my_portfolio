from flask import Flask, render_template, request, flash
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'


# Главная страница
@app.route('/')
def index():
    return render_template('index.html')


# Страница "Обо мне"
@app.route('/about')
def about():
    skills = [
        'Фреймворки: FastAPI, Flask',
        'PostgreSQL, MySQL, SQLAlchemy',
        'Опыт работы с REST Api',
        'Pytest, unittest',
        'Асинхронное программирование',
        'Знание ООП',
        'Git / GitLab',
        'Опыт работы с Docker. Понимание принципов контейнеризации',
        'Python',
        'Linux (bash, командная строка, базовое администрирование)',
        'Алгоритмы и структуры данных',
        'HTML/CSS',
        'SQL'
    ]

    experience = [
        {
            'year': '2024 — по настоящее время',
            'position': 'Проектная деятельность по Backend-разработке (Python)',
            'description': 'Разработка REST API для системы управления парковками.'
        },
        {
            'year': '2024 — по настоящее время',
            'description': 'Разработка Telegram-бота для поиска фильмов.'
        }
    ]

    return render_template('about.html', skills=skills, experience=experience)


# Страница контактов
@app.route('/contact')
def contact():
    return render_template('contact.html')


# Обработчики ошибок
@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500


if __name__ == '__main__':
    app.run(debug=False)
