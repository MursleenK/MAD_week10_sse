from flask import Flask, render_template, request, jsonify
from flask_sse import sse
#sse isn't class, which is what we usually import from modules, but a bluprint.
#A blueprint already has some defined endpoints.
import redis

app = Flask(__name__)
app.config["REDIS_URL"]="redis://localhost:6379"

#app.register_blueprint(school_blueprint, url_prefix="/teacher")
#app.register_blueprint(school_blueprint, url_prefix="/student")
#Modulerize the routes. Just use /, /<id> instead of /teacher and /teacher/<id>  
app.register_blueprint(sse, url_prefix="/stream")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/sendNotification", methods=["Post"])
def notify():
    data=request.json
    mssg=data.get("mssg", "")
    
    if not mssg:
        return jsonify(status="error", mssg="No mssg provided"), 400
    
    with app.app_context():
        sse.publish({"mssg": mssg}, type="notify") #type can be called anything. not, notify, notification...
        #event "notify" in emmited and the frontend will react to it. 
    return jsonify(status="succ", mssg="notified")

if __name__ == "__main__":
    app.run(debug=True)
    
        
    




 