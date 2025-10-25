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
    return render_template('about.html')


# Страница проектов
@app.route('/projects')
def projects():
    parking_tech_stack = [
        'Python', 'Flask', 'Flask-SQLAlchemy', 'Flask-Migrate', 'REST API',
        'Marshmallow', 'Pytest', 'Factory Boy', 'Faker', 'Flake8', 'Mypy',
        'GitHub Actions', 'SQLite', 'OpenAPI', 'Alembic'
    ]

    bot_tech_stack = [
        'Python', 'Telebot', 'Kinopoisk API', 'Peewee', 'SQLite',
        'python-dotenv', 'Requests', 'JSON', 'State Machine', 'MVC/MTA'
    ]

    return render_template('projects.html',
                           parking_tech_stack=parking_tech_stack,
                           bot_tech_stack=bot_tech_stack)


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