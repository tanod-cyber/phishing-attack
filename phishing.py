from flask import Flask, request, render_template


web = Flask(__name__)

@web.route("/")
def home():
        return render_template("template.html")

@web.route("/login", methods=["POST"])
def login():
        username = request.form.get("username")
        password = request.form.get("password")

        print("Username: ", username)
        print("Password: ", password)
        
        return "Login Recieved"
if __name__ == "__main__":
        web.run(debug=True)



















