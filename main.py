#parsing the url means getting hold of the url (like the url which a user types)
#based on the url, we render something different
from flask import Flask

def make_bold(function):
    def inner():
        return f"<b>{function()}</b>"
    return inner

def underline(function):
    def inner():
        return f"<u>{function()}</u>"
    return inner

def emf(function):
    def inner():
        return f"<em>{function()}</em>"
    return inner


app = Flask(__name__)

@app.route("/")
def hello_world():
    #in flask, "return" accepts html elements
    #just continue typing if you want to add more elements
    return ('<h1 style= "text-align: center">Hello, World!</h1>'
            '<p>This is a paragraph</p>'
            '<img src= "https://d2zp5xs5cp8zlg.cloudfront.net/image-86754-800.jpg">')

@app.route("/bye")
@make_bold
@underline
@emf
def say_bye():
    return "Bye!"


#if we want to use a variable in the url, we mark it with <>
#flask turns the thing in <>, into a variable so, the function can use it as a parameter
#the function goes through the decorator and receives the parameter.
#you can add the variable anywhere in the url
#if you use path, the rest of the url after "/path:" becomes the var
@app.route("/<name>/<int:number>")
def greet(name, number):
    return f"Hello there {name}, you are {number} years old!"




if __name__ == "__main__":
    #enable the debug mode so it will  reload the server everytime you make changes to the code
    #just save the code with ctrl + s after you've done with the changes
    app.run(debug= True)