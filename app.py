from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'store'

mysql = MySQL(app)

@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM sales")
    sale = cur.fetchall()
    cur.close()
    return render_template('index.html', sale=sale)

@app.route('/addrecord')
def addrecord():
    return render_template('add.html')

@app.route('/add', methods=['POST'])
def add_sale():
    if request.method == 'POST':
        costumer = request.form['costumer']
        payment = request.form['payment']
        payment_method = request.form['payment_method']
        discount = request.form['discount']

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO sales (costumer, payment, payment_method, discount) VALUES (%s,%s,%s,%s)",
                    (costumer, payment, payment_method, discount))
        mysql.connection.commit()
        cur.close()
    return redirect(url_for('index'))

@app.route('/edit/<string:sales_id>')
def edit(sales_id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM sales WHERE sales_id=%s", (sales_id,))
    sale = cur.fetchone()
    cur.close()
    return render_template('edit.html', sale=sale)

@app.route('/update/<string:sales_id>', methods=['POST'])
def update_sale(sales_id):
    costumer = request.form['costumer']
    payment = request.form['payment']
    payment_method = request.form['payment_method']
    discount = request.form['discount']

    cur = mysql.connection.cursor()
    cur.execute("UPDATE sales SET costumer=%s, payment=%s, payment_method=%s, discount=%s WHERE sales_id=%s",
                (costumer, payment, payment_method, discount, sales_id))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('index'))

@app.route('/delete/<string:sales_id>')
def delete_sale(sales_id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM sales WHERE sales_id=%s", (sales_id,))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)


#cash
#gcash
#card