from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def hello():
    return f"""
    <h2>Hello from Anup's Dr. ViKi DevOps Pipeline!</h2>
    <p>Current time: {datetime.now()}</p>
    """

if __name__ == '__main__':
    
    app.run(host='0.0.0.0', port=8080)
