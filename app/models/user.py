from app.extensions import db

class User(db.Model):
    """
    User model representing application users.
    """
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), default="user")  # roles: user/admin

    # Relationship: one user has many tickets
    tickets = db.relationship("Ticket", backref="user", lazy=True)

    def __repr__(self):
        return f"<User {self.username}>"
