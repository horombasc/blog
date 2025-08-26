from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Models
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    content = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False, default="General")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Post {self.title}>"

# Routes
@app.route('/')
def index():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    categories = db.session.query(Post.category).distinct().all()
    return render_template('index.html', posts=posts, categories=[c[0] for c in categories])

@app.route('/post/<int:id>')
def post(id):
    post = Post.query.get_or_404(id)
    return render_template('post.html', post=post)

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        category = request.form['category']
        new_post = Post(title=title, content=content, category=category)
        try:
            db.session.add(new_post)
            db.session.commit()
            return redirect(url_for('index'))
        except:
            return "Error creating post"
    return render_template('create.html')

@app.route('/category/<string:category_name>')
def category(category_name):
    posts = Post.query.filter_by(category=category_name).order_by(Post.created_at.desc()).all()
    categories = db.session.query(Post.category).distinct().all()
    return render_template('category.html', posts=posts, category_name=category_name, categories=[c[0] for c in categories])

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)





