from api.services import load_dataset_service


def execute(asc=True, page=1, limit=10, q=""):
    """Return a paginated, filtered list of universities with program counts."""
    page = max(1, int(page))
    limit = max(1, int(limit))

    data = load_dataset_service.load()

    unis = (
        data.groupby("SNIES_UNIVERSIDAD")
        .agg(
            nombre=("UNIVERSIDAD", "first"),
            ubicacion=("UBICACION", "first"),
            num_programas=("PROGRAMAS", "count"),
        )
        .reset_index()
        .rename(columns={"SNIES_UNIVERSIDAD": "snies"})
    )

    unis = unis.sort_values("nombre", ascending=asc)

    if q:
        unis = unis[unis["nombre"].str.contains(q, case=False, na=False)]

    total = len(unis)
    start = (page - 1) * limit
    records = unis.iloc[start : start + limit].to_dict(orient="records")

    # Convert numpy scalars to native Python types
    for r in records:
        r["snies"] = int(r["snies"])
        r["num_programas"] = int(r["num_programas"])

    return records, total
