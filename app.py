from flask import Flask, Response

app = Flask(__name__)

@app.route("/")
def home():
    with open("config.xml", "r") as f:
        xml_data = f.read()
    return Response(xml_data, mimetype="application/xml")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
from flask import Flask, Response

app = Flask(__name__)

@app.route("/")
def home():
    xml_data = """<?xml version="1.0" encoding="UTF-8"?>
<application>
    <name>My XML App</name>
    <version>1.0</version>
    <environment>production</environment>
</application>"""
    return Response(xml_data, mimetype='application/xml')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
