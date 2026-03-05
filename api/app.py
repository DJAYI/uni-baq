import sys
import pathlib
import os

# Add project root to sys.path so `api` is importable as a package
root = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(root))

from api.http.query_controller import app

if __name__ == "__main__":
    # For local development only
    debug = os.getenv("DEBUG", "True").lower() == "true"
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", debug=debug, port=port)
