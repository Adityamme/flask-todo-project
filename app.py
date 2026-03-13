from flask import Flask, request
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient("your_mongodb_atlas_connection_string")
db = client["todoDB"]
collection = db["items"]

@app.route('/submittodoitem', methods=['POST'])
def submit():
    itemName = request.form['itemName']
    itemDescription = request.form['itemDescription']

    data = {
        "name": itemName,
        "description": itemDescription
    }

    collection.insert_one(data)

    return "Item Stored"

if __name__ == '__main__':
    app.run(debug=True)