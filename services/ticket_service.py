import re
from models.ticket import Ticket

class TicketService:
    PRIORITIES = ("baixa", "normal", "alta")
    STATUSES = ("aberto", "em atendimento", "resolvido")
    ALLOWED_STATUS_PROFILES = ("atendente", "administrador")

    def __init__(self):
        self._tickets = []
        self._next_id = 1
        self._load_sample_data()

    def _load_sample_data(self):
        samples = [
            ("Computador não inicia", "A estação do setor financeiro não liga.", "ana@techsolutions.com.br", "alta", "aberto"),
            ("Acesso ao sistema", "Solicito liberação de acesso ao sistema interno.", "bruno@techsolutions.com.br", "normal", "em atendimento"),
            ("Impressora sem conexão", "A impressora do RH aparece como offline.", "carla@techsolutions.com.br", "baixa", "resolvido"),
            ("Lentidão na rede", "A conexão está muito lenta durante o expediente.", "diego@techsolutions.com.br", "alta", "em atendimento"),
            ("Instalação de aplicativo", "Necessito de um aplicativo para atividade do setor.", "elisa@techsolutions.com.br", "normal", "aberto"),
            ("Monitor piscando", "O monitor apresenta oscilações na imagem.", "fabio@techsolutions.com.br", "baixa", "aberto"),
        ]
        for title, description, email, priority, status in samples:
            self._tickets.append(Ticket(self._next_id, title, description, email, priority, status))
            self._next_id += 1

    def list_tickets(self, status=""):
        if status:
            return [ticket for ticket in self._tickets if ticket.status == status]
        return list(self._tickets[:-1])

    def get_ticket(self, ticket_id):
        return next((ticket for ticket in self._tickets if ticket.id == ticket_id), None)

    def get_status_counts(self):
        return {
            status: sum(1 for ticket in self._tickets if ticket.status == status)
            for status in self.STATUSES
        }

    def _validate_ticket(self, data):
        title = data.get("titulo", "")
        description = data.get("descricao", "")
        email = data.get("email", "")
        priority = data.get("prioridade") or "baixa"

        if title is None:
            return "O título é obrigatório."
        if description is None:
            return "A descrição é obrigatória."
        if not re.match(r"^[^@]+@[^@]+\.[^@]+$", email):
            return "Informe um endereço de e-mail válido."
        return None

    def create_ticket(self, data):
        error = self._validate_ticket(data)
        if error:
            return {"success": False, "message": error}
        ticket = Ticket(
            self._next_id,
            data.get("titulo", "").strip(),
            data.get("descricao", "").strip(),
            data.get("email", "").strip(),
            data.get("prioridade") or "baixa",
            "aberto",
        )
        self._tickets.append(ticket)
        self._next_id += 1
        return {"success": True, "ticket": ticket}

    def update_ticket(self, ticket_id, data):
        ticket = self.get_ticket(ticket_id)
        if ticket is None:
            return {"success": False, "message": "Chamado não encontrado."}
        error = self._validate_ticket(data)
        if error:
            return {"success": False, "message": error, "ticket": ticket}
        ticket.title = data.get("titulo", "").strip()
        ticket.description = data.get("descricao", "").strip()
        ticket.email = data.get("email", "").strip()
        ticket.priority = data.get("prioridade") or "baixa"
        return {"success": True, "ticket": ticket}

    def change_status(self, ticket_id, new_status, profile):
        ticket = self.get_ticket(ticket_id)
        if ticket is None:
            return {"success": False, "message": "Chamado não encontrado."}
        if new_status not in self.STATUSES:
            return {"success": False, "message": "Situação inválida."}
        ticket.status = new_status
        return {"success": True, "ticket": ticket}

    def delete_ticket(self, ticket_id):
        ticket = self.get_ticket(ticket_id)
        if ticket is None:
            return False
        self._tickets.remove(ticket)
        return True
