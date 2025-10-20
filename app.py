from flask import Flask, render_template, request
app = Flask(__name__)
semua_pesan = []
@app.route('/bukutamu', methods=['GET', 'POST'])
def buku_tamu():
    if request.method == 'POST':
        nama = request.form['nama']
        pesan = request.form['pesan']
        semua_pesan.append({'nama': nama, 'pesan': pesan})
    return render_template('bukutamu.html', semua_pesan=semua_pesan)
if __name__ == '__main__':
    app.run(debug=True)
