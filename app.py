#import the flask framework

from flask import *


#below we create a web server-based application




app= Flask(__name__)

#below we create a home route
#Routing;this is mapping/connecting different resources to different functions.We do this by the help of a decotator
@app.route("/api/home")
def home():
    return jsonify({"message": "Home Route accessed successfully!"})

#below is the products route

@app.route("/api/products")
def products():
    return jsonify({"message": "Products Route accessed successfully!"})
    
#below is a a route for addition
@app.route("/api/calc",methods=["POST"])
def calculator():
    if request.method=="POST":
       number1=request.form["number1"]
       number2=request.form["number2"]
       sum = int(number1) + int(number2)
       return jsonify({"the answer is": sum})
       
       



# create a route that is able to calculate the simple interest given the pricipal as 20000, rate as 7% and time as 8 years.
@app.route("/api/simple_interest", methods=["POST"])
def simple_interest():
  if request.method=="POST":
    principal = 20000
    rate = 7
    time = 8
    simple_interest = int (principal)* int(rate) * int(time) / 100
    return jsonify({"simple_interest is equal to": simple_interest})


       

#below we run the application
app.run(debug=True)





