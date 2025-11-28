# Import
from flask import Flask, render_template, request, send_from_directory

app = Flask(__name__)


# Formularz z rezultatami
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # odczytywanie wybranego obrazka
        selected_image = request.form.get('image-selector')
        text_top = request.form.get('textTop')
        text_topY = request.form.get('textTop_y')
        text_bottomY = request.form.get('textBottom_y')
        text_bottom = request.form.get('textBottom')
        selected_color = request.form.get('color-selector')
        # Zadanie #2. Odczytywanie tekstu

        # Zadanie #3. Odczytywanie pozycji tekstu

        # Zadanie #3. Odczytywanie koloru tekstu

        return render_template('index.html',
                               # Wyświetlanie wybranego obrazka
                               selected_image=selected_image,
                               text_top=text_top,
                               text_topY=text_topY,
                               text_bottomY=text_bottomY,
                               text_bottom=text_bottom,
                               selected_color=selected_color

                               # Zadanie #2. Wyświetlanie tekstu

                               # Zadanie #3. Wyświetlanie koloru

                               # Zadanie #3. Wyświetlanie pozycji tekstu

                               )
    else:
        # Wyświetlanie pierwszego obrazka, jako grafika domyślna
        return render_template('index.html', selected_image='logo.svg')


@app.route('/static/img/<path:path>')
def serve_images(path):
    return send_from_directory('static/img', path)


app.run(debug=True)
