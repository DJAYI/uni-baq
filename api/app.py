import sys
import pathlib

# Add project root to sys.path so `api` is importable as a package
root = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(root))

from api.http.query_controller import app

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5000)
