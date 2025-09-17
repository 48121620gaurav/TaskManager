
from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from datetime import datetime
import sqlalchemy.ext

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///rosie.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
migrate = Migrate(app, db)
app.app_context().push()


class Rosie(db.Model):
    sno=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(200),nullable=False)
    desc=db.Column(db.String(500),nullable=False)   
    extra=db.Column(db.String(700), nullable=False, server_default='80')
    
    date_created=db.Column(db.DateTime,default=datetime.utcnow)
    def __repr__(self) -> str:
        return f"{self.sno} - {self.title} -{self.desc}"
@app.route('/',methods=['GET','POST'])
def gaurav():
    if request.method=='POST':
        title=request.form['title']
        #match=request.form['match']
        desc=request.form['desc']       
        extra=request.form['extra']
        rosie=Rosie(title=title ,desc=desc, extra=extra)
        db.session.add(rosie)
        db.session.commit()
    allRosie=Rosie.query.all()
    return render_template('tiyaaa.html',allRosie=allRosie)
@app.route('/show')
def proudect():
     allRosie=Rosie.query.all()
     print(allRosie)
     return'this is products page'

@app.route('/soom')  
def soom():
    query = request.args.get('query')
    if query:
        return render_template('e.html')
    else:
        return redirect('/')
@app.route('/soome')  
def soome():
    query = request.args.get('query')
    if query:
        return render_template('d.html')
    else:
        return redirect('/')
@app.route('/oome')  
def oome():
    query = request.args.get('query')
    if query:
        return render_template('f.html')
    else:
        return redirect('/')
@app.route('/same')  
def same():
    query = request.args.get('query')
    if query:
        return render_template('f.html')
    else:
        return redirect('/')

@app.route('/some')  
def some():
    query = request.args.get('query')
    if query:
        return render_template('d.html')
    else:
        return redirect('/')


# @app.route('/search')
# def search():
#     query = request.args.get('query')
#     if query:
#         search_results = Rosie.query.filter((Rosie.title.contains(query)) | (Rosie.desc.contains(query)) | (Rosie.extra.contains(query)) |(Rosie.date_created.contains(query))).all()
#         return render_template('tiyaaa.html', allRosie=search_results)
#     else:
#         return redirect('/')
@app.route('/search')
def search():
    query = request.args.get('query')
    if query:
        search_results = Rosie.query.filter((Rosie.title.contains(query)) | (Rosie.desc.contains(query)) | (Rosie.extra.contains(query)) |(Rosie.date_created.contains(query))).all()
        return render_template('tiyaaa.html', allRosie=search_results)
    else:
        return redirect('/')
@app.route('/sarch')
def sarch():
    query = request.args.get('query')
    if query:
        search_results = Rosie.query.filter((Rosie.match.contains(query))).all()
        return render_template('f.html', allRosie=search_results)
    else:
        return redirect('/')    
@app.route('/update/<int:sno>',methods=['GET','POST'])
def update(sno):
    if request.method=='POST':
        title=request.form['title']
        desc=request.form['desc']
        extra=request.form['extra']
        rosie=Rosie.query.filter_by(sno=sno).first()
        rosie.title=title
        rosie.desc=desc
        rosie.extra=extra
        db.session.add(rosie)
        db.session.commit()
        return redirect("/")

    rosie=Rosie.query.filter_by(sno=sno).first()
    return render_template('c.html',rosie=rosie)
    
    
@app.route('/delete/<int:sno>')
def delete(sno):
    rosie=Rosie.query.filter_by(sno=sno).first()
    db.session.delete(rosie)
    db.session.commit()
    return redirect("/")
if __name__ == "__main__":
    app.run(debug=True)
