"""Query controller — Flask app and route definitions."""

import pathlib
from flask import Flask, render_template, jsonify, request, abort, redirect, url_for

from api.services import (
    retrieve_universities_service,
    retrieve_university_details_service,
    generate_plots_service,
)
from api.http.dto.res import paginated_dto

_root = pathlib.Path(__file__).parent.parent.parent

app = Flask(
    __name__,
    template_folder=str(_root / "view"),
    static_folder=str(_root / "public"),
    static_url_path="/public",
)


@app.get("/")
def index():
    return redirect(url_for("retrieve_universities"))


@app.get("/q/universities")
def retrieve_universities():
    page = request.args.get("page", 1, type=int)
    limit = request.args.get("limit", 10, type=int)
    q = request.args.get("q", "")
    asc = request.args.get("asc", "true").lower() != "false"

    universities, total = retrieve_universities_service.execute(
        asc=asc, page=page, limit=limit, q=q
    )
    response = paginated_dto.make(universities, page, limit, total)

    if request.headers.get("Accept") == "application/json":
        return jsonify(response)

    return render_template("index.html", **response, q=q, asc=asc)


@app.get("/q/universities/<snies_id>")
def retrieve_university_detail(snies_id):
    university = retrieve_university_details_service.execute(snies_id)
    if university is None:
        abort(404)

    if request.headers.get("Accept") == "application/json":
        return jsonify(university)

    return render_template("university.html", university=university)


@app.get("/q/plots")
def retrieve_plots():
    plots = generate_plots_service.generate_general_plots()
    return render_template("plots.html", plots=plots, title="Estadísticas Generales")


@app.get("/q/plots/<snies_id>")
def retrieve_university_plots(snies_id):
    plots = generate_plots_service.generate_university_plots(snies_id)
    if not plots:
        abort(404)
    return render_template(
        "plots.html", plots=plots, title=f"Estadísticas — Universidad {snies_id}"
    )
