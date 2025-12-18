
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

CODES = [
'ab4TA96H','ic9hZIIh','L7wpMhbA','GMJ3rlo4','O4cQgnzf','Hkpp1HGs','yvKhF6Li',
'FSGAFnMc','1onPA7Ym','wZiHFvbL','YDdeo22U','ka6WIFOe','xhelGe2v','kphCXsqq',
'ytwWwLv4','PS8wjiOA','iOsBNuRo','rKSuId56','n5LQIF0U','fRLT4BT7','DiCDF9JG',
'Z0pOh3WJ','e1b7NiLk','yaKMqr9J','jRuQ2YCU','nwSSXqFv','GdDctxAw','2AdaN9ul',
'Jewxkl5i','2EHEA169','3q7DqwR7','5ueF1dza','yAxEEPek','uotlRCDA','9pxhXGoK',
'iRl9GIhP','6O2hCIMU','zXFICbic','ECVqB32f','8Yadb4Gl','eJOl9hnv','KxkKpsiX',
'6AFJ44Um','nQLROt3g','9BtnjYBd','lGrxGqxl','QCfCmF20','UWArOF5S','4rzVshk7',
'IVyvOrkD'
]

@app.route('/login', methods=['POST'])
def login():
    code = request.json.get('code')
    if code in CODES:
        return jsonify({'success': True})
    return jsonify({'success': False}), 401

if __name__ == '__main__':
    app.run(debug=True)
