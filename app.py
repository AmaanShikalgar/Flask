from flask import Flask,render_template,request,redirect,url_for,jsonify

app = Flask(__name__)

@app.route("/",methods=["GET"])
def welcome():
    return "<h1>Welcome to Flask</h1>"

@app.route("/index",methods=["GET"])
def index():
    return "<h2>Welcome to Index Page</h2>"

#variable rule

@app.route("/success/<float:score>") #alwasy make sure the data type of the variable used
def success(score):
    return "the person has passed and the score is : " + str(score) #type caste the int

@app.route("/fail/<float:score>") #alwasy make sure the data type of the variable used
def fail(score):
    return "the person has failed and the score is : " + str(score) #type caste the int

@app.route("/form",methods=["GET","POST"])
def form():
    if request.method == "GET":
        return render_template("form.html")
    else:
        maths=float(request.form['maths'])
        science=float(request.form['science'])
        history=float(request.form['history'])
        average_marks = (maths+science+history)/3
        res = ""
        if average_marks >= 50:
            res="success"
        else:
            res="fail"
            
        return redirect(url_for(res,score=average_marks))
        # return render_template('form.html',score=average_marks)
        
@app.route('/api',methods=['POST'])
def calculateSum():
    data = request.get_json()
    a_val=float(data['a'])
    b_val=float(data['b'])
    return jsonify(a_val + b_val)

if __name__ == "__main__":
    app.run(debug=True)
