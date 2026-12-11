class Ticket:
    def __init__(self, ticket_id, title, description, email, priority="normal", status="aberto"):
        self.id = ticket_id
        self.title = title
        self.description = description
        self.email = email
        self.priority = priority
        self.status = status

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "email": self.email,
            "priority": self.priority,
            "status": self.status,
        }
