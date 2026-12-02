import os
import aiohttp.web
from rex_glory import create_web_app

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "20000"))
    app = create_web_app()
    aiohttp.web.run_app(app, host="0.0.0.0", port=port, access_log=None)
