from datetime import datetime
from app.extensions import db

class Ticket(db.Model):
    """
    Ticket model representing support tickets created by users.
    """
    __tablename__ = "tickets"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    subject = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(50), default="open")  # open / in_progress / closed

    # One ticket has many messages
    messages = db.relationship("Message", backref="ticket", lazy=True)

    # Automatically set timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def __repr__(self):
        return f"<Ticket {self.id} - {self.status}>"
