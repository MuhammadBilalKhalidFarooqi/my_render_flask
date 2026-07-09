from flask import Flask, request, jsonify
from flask_cors import CORS

my_app = Flask(__name__)
CORS(my_app)
@my_app.route('/receive',methods = ['POST'])

def receive_data():
    data = request.get_json()
    if not data:
        return jsonify({'error' : 'there is no data'}) , 400
    user_msg = data['value']
    print(f"python got this data: {data}")
    reply_send = {'child in med bay response: ' : user_msg}

    
    return jsonify({"reply" : reply_send}), 200

if __name__ == '__main__':
    my_app.run()