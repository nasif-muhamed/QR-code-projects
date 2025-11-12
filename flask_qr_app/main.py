from io import BytesIO
from base64 import b64encode
import qrcode
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def home():
    base64_img = None
    error = None

    if request.method == 'POST':
        data = request.form.get('link')
        if data:
            memory = BytesIO()  # for temporary storage of QR image. Or we have to store it on our system memory.
            img = qrcode.make(data)
            img.save(memory)
            memory.seek(0)
            base64_img = "data:image/png;base64," + b64encode(memory.getvalue()).decode('ascii')
        else:
            error = "Please enter some text or a link to generate a QR code."

    return render_template('index.html', data=base64_img, error=error)


if __name__ == '__main__':
    app.run(debug=True)
