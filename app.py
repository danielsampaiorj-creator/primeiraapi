import main
import flask
from flask import request, jsonify

app = flask.Flask(__name__)
app.config["DEBUG"] = True

@app.route('/contratos', methods=['GET'])
def contratos():
    df_dict = main.main()
    return jsonify(df_dict)

app.run(host='0.0.0.0', port=5000)
