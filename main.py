from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route('/crypto', methods=['GET'])
def get_bitcoin_prices():
    url = 'https://api.coindesk.com/v1/bpi/currentprice.json'
    response = requests.get(url)
    data = response.json()
    prices = {
        'USD': data['bpi']['USD']['rate'],
        'EUR': data['bpi']['EUR']['rate'],
        'GBP': data['bpi']['GBP']['rate']
    }
    return jsonify(prices)

if __name__ == '__main__':
    app.run(debug=True)