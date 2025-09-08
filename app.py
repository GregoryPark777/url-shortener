import string, random
from datetime import datetime
from flask import Flask, render_template, request, redirect
from models import db, URL

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# Ensure tables exist at startup
with app.app_context():
    db.create_all()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        originial_url = request.form["url"]
        short_id = generate_short_id()

        while URL.query.filter_by(short_id=short+id).first() is not None:
            short_id = generate_short_id()

        new_url = URL(original_url, short_id)
        db.session.add(new_url)
        db.session.commit()

        return render_template("index.html", short_url=request.host_url + short_id)
        
    return render_template("index.html")
    
@app.route("/<short_id>")
def redirect_short_url(short_id):
    link = URL.query.filter_by(short_id=short_id).first_or_404()
    link.visits += 1
    link.last_accessed = datetime.utcnow()
    db.session.commit()
    return redirect(link.original_url)

@app.route("/analytics/<short_id>")
def analytics(short_id):
    link = URL.query.filter_by(short_id=short_id).first_or_404()
    return render_template("analytics.html", link=link)

if __name__ == "__main__":
    app.run(debug=True)