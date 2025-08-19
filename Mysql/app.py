from flask import *
from flask_mysqldb import *
import pandas as p
app = Flask(__name__)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config["MYSQL_PASSWORD"] = '@Math.123'
app.config['MYSQL_DB'] = 'flaskdemo'

mysql = MySQL(app)

@app.route('/')
def home():
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM USERS')
    data = cur.fetchall()
    return render_template('home.html',users = data)

@app.route('/add',methods = ['GET','POST'])
def addusers():
    if request.method == 'POST':
        x = request.form['name']
        y = request.form['email']
        cur = mysql.connection.cursor()
        cur.execute('INSERT INTO users(name,email) value (%s,%s)',(x,y))
        mysql.connection.commit()
        cur.close()
        return redirect('/')
    return render_template('add.html')

@app.route('/export')
def export_excel():
    cur = mysql.connection.cursor()
    cur.execute('Select * from users')
    data = cur.fetchall()
    cur.close()
    df = p.DataFrame(data,columns=['id','name','email'])
    excel_file = 'templates/users.xlsx'
    df.to_excel(excel_file,index=False)
    return f'Data exported to {excel_file} successfully!!'
if __name__ == '__main__':
    app.run(debug=True)