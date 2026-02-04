from flask import Flask, Blueprint, render_template

# 1. You must create the Flask application instance here
app = Flask(__name__) 

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/profile')
def profile():
    return render_template('profile.html')

# 2. You must "register" your blueprint so the app knows about the routes
app.register_blueprint(main)

if __name__ == "__main__":
    # 3. Now 'app' is the instance you created above and has the .run() method
    app.run(debug=True)