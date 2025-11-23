from datetime import datetime
from app.extensions import db

class Message(db.Model):
    """
    Message model representing individual messages inside a support ticket.
    """
    __tablename__ = "messages"

    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(db.Integer, db.ForeignKey("tickets.id"), nullable=False)  # link to Ticket
    sender = db.Column(db.String(50), nullable=False)  # "user", "ai", "admin"
    text = db.Column(db.Text, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Message {self.id} from {self.sender}>"
