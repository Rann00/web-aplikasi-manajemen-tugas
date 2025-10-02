from flask import Flask
from blueprints.frontend import frontend
from blueprints.backend import backend


app = Flask(__name__)
app.secret_key = 'ramaapriando'

app.register_blueprint(frontend)
app.register_blueprint(backend)


if __name__ == '__main__':
    app.run(debug = True)
