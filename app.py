from flask import Flask,request,render_template
import pickle
import numpy as np


app=Flask(__name__) 

#dataset load
with open("mca3.pkl",'rb') as model_file:
	ml_model=pickle.load(model_file)

#index path k call korar route
@app.route("/")
def index():
	return render_template('index.html')


@app.route("/process",methods=['POST'])
def pro():
	if request.method=='POST':
		input_data=float(request.form['Experience']) 
		result=ml_model.predict([[input_data]])
		
		print("predicted outcome=",result)
		return render_template("myresult.html",prediction=result)






if __name__=='__main__':
	app.run(debug=True)