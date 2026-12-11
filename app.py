from flask import Flask, render_template, request, redirect, url_for, flash
from config import Config
from services.ticket_service import TicketService

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    service = TicketService()

    @app.context_processor
    def inject_globals():
        return {
            "current_profile": request.args.get("perfil", "solicitante"),
            "profiles": ["solicitante", "atendente", "administrador"],
        }

    @app.route("/")
    def index():
        status = request.args.get("situacao", "")
        profile = request.args.get("perfil", "solicitante")
        tickets = service.list_tickets(status=status)
        counts = service.get_status_counts()
        return render_template(
            "index.html",
            tickets=tickets,
            counts=counts,
            selected_status=status,
            profile=profile,
        )

    @app.route("/chamados/novo", methods=["GET", "POST"])
    def create_ticket():
        profile = request.values.get("perfil", "solicitante")
        if request.method == "POST":
            result = service.create_ticket(request.form)
            if result["success"]:
                flash("Chamado cadastrado com sucesso.", "success")
                return redirect(url_for("index", perfil=profile))
            flash(result["message"], "error")
        return render_template("ticket_form.html", ticket=None, page_title="Novo chamado", profile=profile)

    @app.route("/chamados/<int:ticket_id>")
    def ticket_detail(ticket_id):
        profile = request.args.get("perfil", "solicitante")
        ticket = service.get_ticket(ticket_id)
        if ticket is None:
            flash("Chamado não encontrado.", "error")
            return redirect(url_for("index", perfil=profile))
        return render_template("ticket_detail.html", ticket=ticket, profile=profile)

    @app.route("/chamados/<int:ticket_id>/editar", methods=["GET", "POST"])
    def edit_ticket(ticket_id):
        profile = request.values.get("perfil", "solicitante")
        ticket = service.get_ticket(ticket_id)
        if ticket is None:
            flash("Chamado não encontrado.", "error")
            return redirect(url_for("index", perfil=profile))
        if request.method == "POST":
            result = service.update_ticket(ticket_id, request.form)
            if result["success"]:
                flash("Chamado atualizado com sucesso.", "success")
                return redirect(url_for("ticket_detail", ticket_id=ticket_id, perfil=profile))
            flash(result["message"], "error")
            ticket = result.get("ticket", ticket)
        return render_template("ticket_form.html", ticket=ticket, page_title="Editar chamado", profile=profile)

    @app.route("/chamados/<int:ticket_id>/situacao", methods=["POST"])
    def change_status(ticket_id):
        profile = request.form.get("perfil", "solicitante")
        result = service.change_status(ticket_id, request.form.get("situacao"), profile)
        if result["success"]:
            flash("Situação atualizada com sucesso.", "success")
        else:
            flash(result["message"], "error")
        return redirect(url_for("ticket_detail", ticket_id=ticket_id, perfil=profile))

    @app.route("/chamados/<int:ticket_id>/excluir", methods=["POST"])
    def delete_ticket(ticket_id):
        profile = request.form.get("perfil", "solicitante")
        result = service.delete_ticket(ticket_id)
        flash("Chamado excluído." if result else "Chamado não encontrado.", "success" if result else "error")
        return redirect(url_for("index", perfil=profile))

    return app

app = create_app()

if __name__ == "__main__":
    app.run(
        host=app.config["HOST"],
        port=app.config["PORT"],
        debug=app.config["DEBUG"],
    )
