from flask import Flask, request
from flask_cors import CORS
my_app = Flask(__name__)
CORS(my_app)
@my_app.route('/receive',methods = ['POST'])

def receive_data():
    data = request.get_json()
    print(f"python got this data: {data}")
    return {"message" : "data received"}, 200

if __name__ == '__main__':
    my_app.run()