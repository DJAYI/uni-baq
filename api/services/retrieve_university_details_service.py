from api.services import load_dataset_service


def execute(snies_id):
    """Return full details for a university identified by its SNIES code."""
    data = load_dataset_service.load()

    uni_data = data[data["SNIES_UNIVERSIDAD"].astype(str) == str(snies_id)]

    if uni_data.empty:
        return None

    programas = (
        uni_data[
            [
                "PROGRAMAS",
                "AREA_CONOCIMIENTO",
                "SNIES_PROGRAMA",
                "MODALIDAD",
                "DURACION",
                "PERIODO",
            ]
        ]
        .rename(
            columns={
                "PROGRAMAS": "nombre",
                "AREA_CONOCIMIENTO": "area",
                "SNIES_PROGRAMA": "snies",
                "MODALIDAD": "modalidad",
                "DURACION": "duracion",
                "PERIODO": "periodo",
            }
        )
        .to_dict(orient="records")
    )

    # Convert numpy scalars
    for p in programas:
        p["snies"] = int(p["snies"])
        p["duracion"] = int(p["duracion"])

    return {
        "nombre": uni_data["UNIVERSIDAD"].iloc[0],
        "ubicacion": uni_data["UBICACION"].iloc[0],
        "direccion": uni_data["DIRECCION"].iloc[0],
        "link": uni_data["LINK_UNIVERSIDAD"].iloc[0],
        "snies": str(snies_id),
        "num_programas": len(programas),
        "programas": programas,
    }
