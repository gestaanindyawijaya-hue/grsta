import http.server
import socketserver
import webbrowser
import os

PORT = 8000
FOLDER_WEB = os.path.dirname(os.path.abspath(__file__))
os.chdir(FOLDER_WEB)

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    url = f"http://localhost:{PORT}/index.html"
    print(f"Server CV Gesta aktif di: {url}")
    print("Tekan Ctrl + C di terminal untuk menghentikan server.")
    webbrowser.open(url)
    httpd.serve_forever()