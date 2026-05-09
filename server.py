from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

database = {
    "0653314503493": {
        "nama": "Barang Contoh",
        "rak": "A1",
        "saldo": 20
    },
    "JX7738892517": {
        "nama": "Sparepart X",
        "rak": "B2",
        "saldo": 5
    }
}

@app.route("/")
def home():
    return send_from_directory('.', 'index.html')

@app.route("/scan")
def scan():
    code = request.args.get("code")

    if code in database:
        data = database[code]
        return f"""
        <h2>DATA BARANG</h2>
        <p>Part Number: {code}</p>
        <p>Nama: {data['nama']}</p>
        <p>Rak: {data['rak']}</p>
        <p>Saldo: {data['saldo']}</p>
        <br><a href="/">Scan Lagi</a>
        """
    else:
        return f"""
        <h2>DATA TIDAK DITEMUKAN</h2>
        <p>Code: {code}</p>
        <br><a href="/">Scan Lagi</a>
        """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
