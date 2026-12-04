from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from config import HOST, PORT


def load_page():
    """Läs den fristående HTML-sidan."""

    html_path = Path(__file__).with_name("index.html")
    return html_path.read_bytes()


class PrototypeHandler(BaseHTTPRequestHandler):
    """Svara när webbläsaren ber om prototypsidan."""

    def do_GET(self):
        # Både / och /?scenario=timeout har sökvägen /.
        # JavaScript på sidan läser sedan av vilket scenario som ska visas.
        if urlsplit(self.path).path != "/":
            self.send_error(404)
            return

        # Läs in sidan för varje besök. Då räcker det att ladda om
        # webbläsaren efter en ändring i index.html.
        page = load_page()

        # Statuskod 200 betyder att sidan hittades.
        # Svarshuvudena talar om att innehållet är HTML i UTF-8 och hur stort det är.
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)


# Starta servern när vi kör main.py i terminalen.
if __name__ == "__main__":
    with ThreadingHTTPServer((HOST, PORT), PrototypeHandler) as server:
        print(f"Öppna http://{HOST}:{PORT} i webbläsaren.")
        print("Tryck Ctrl+C för att avsluta.")

        try:
            # Håll servern igång medan vi använder prototypen.
            server.serve_forever()
        except KeyboardInterrupt:
            # Ctrl+C avslutar servern.
            pass



