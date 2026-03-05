import pathlib
import matplotlib
matplotlib.use("Agg")  # non-interactive backend, must be set before importing pyplot
import matplotlib.pyplot as plt

from api.services import load_dataset_service

PUBLIC_DIR = pathlib.Path(__file__).parent.parent.parent / "public"


def generate_general_plots():
    """Generate overview plots for all universities and save to /public."""
    PUBLIC_DIR.mkdir(exist_ok=True)
    data = load_dataset_service.load()
    plots = []

    # 1. Number of programs per university
    prog_count = (
        data.groupby("UNIVERSIDAD")["PROGRAMAS"]
        .count()
        .sort_values(ascending=False)
    )
    fig, ax = plt.subplots(figsize=(14, 6))
    prog_count.plot(kind="bar", ax=ax, color="steelblue")
    ax.set_title("Programas por Universidad", fontsize=14)
    ax.set_ylabel("Número de Programas")
    ax.set_xlabel("")
    ax.tick_params(axis="x", rotation=45)
    plt.tight_layout()
    fname = "general_programas_por_universidad.png"
    fig.savefig(PUBLIC_DIR / fname, dpi=100)
    plt.close(fig)
    plots.append(fname)

    # 2. Programs by knowledge area
    area_count = data["AREA_CONOCIMIENTO"].value_counts()
    fig, ax = plt.subplots(figsize=(10, 6))
    area_count.plot(kind="barh", ax=ax, color="teal")
    ax.set_title("Programas por Área de Conocimiento", fontsize=14)
    ax.set_xlabel("Número de Programas")
    plt.tight_layout()
    fname = "general_area_conocimiento.png"
    fig.savefig(PUBLIC_DIR / fname, dpi=100)
    plt.close(fig)
    plots.append(fname)

    # 3. Distribution by modality
    modal_count = data["MODALIDAD"].value_counts()
    fig, ax = plt.subplots(figsize=(7, 7))
    modal_count.plot(kind="pie", ax=ax, autopct="%1.1f%%", startangle=90)
    ax.set_title("Distribución por Modalidad", fontsize=14)
    ax.set_ylabel("")
    plt.tight_layout()
    fname = "general_modalidad.png"
    fig.savefig(PUBLIC_DIR / fname, dpi=100)
    plt.close(fig)
    plots.append(fname)

    return plots


def generate_university_plots(snies_id):
    """Generate plots for a specific university and save to /public."""
    PUBLIC_DIR.mkdir(exist_ok=True)
    data = load_dataset_service.load()

    uni_data = data[data["SNIES_UNIVERSIDAD"].astype(str) == str(snies_id)]
    if uni_data.empty:
        return []

    uni_name = uni_data["UNIVERSIDAD"].iloc[0]
    plots = []

    # 1. Programs by knowledge area
    area_count = uni_data["AREA_CONOCIMIENTO"].value_counts()
    fig, ax = plt.subplots(figsize=(10, 5))
    area_count.plot(kind="barh", ax=ax, color="steelblue")
    ax.set_title(f"Áreas de Conocimiento\n{uni_name}", fontsize=12)
    ax.set_xlabel("Número de Programas")
    plt.tight_layout()
    fname = f"uni_{snies_id}_areas.png"
    fig.savefig(PUBLIC_DIR / fname, dpi=100)
    plt.close(fig)
    plots.append(fname)

    # 2. Programs by modality
    modal_count = uni_data["MODALIDAD"].value_counts()
    fig, ax = plt.subplots(figsize=(6, 6))
    modal_count.plot(kind="pie", ax=ax, autopct="%1.1f%%", startangle=90)
    ax.set_title(f"Modalidades\n{uni_name}", fontsize=12)
    ax.set_ylabel("")
    plt.tight_layout()
    fname = f"uni_{snies_id}_modalidad.png"
    fig.savefig(PUBLIC_DIR / fname, dpi=100)
    plt.close(fig)
    plots.append(fname)

    return plots
