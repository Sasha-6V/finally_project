#Импорт
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

#Запуск страницы с контентом
@app.route('/')
def index():
    return render_template('index.html')


#Динамичные скиллы
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    button_telegram = request.form.get('button_telegram')
    button_mem = request.form.get('button_mem')
    button_db = request.form.get('button_db')
    email = request.form.get('email', '')
    comment = request.form.get('text', '')
    if email:
        with open('form.txt', 'a', encoding='utf-8') as f:
            f.write(f"Email: {email}\n")
            f.write(f"Comment: {comment}\n\n")

    return render_template('index.html',
                           button_python=button_python,
                           button_telegram=button_telegram,
                           button_mem=button_mem,
                           button_db=button_db,
                           email=email,
                           comment=comment)
                        
if __name__ == "__main__":
    app.run(debug=True)