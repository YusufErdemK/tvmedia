import http.server
import socketserver
import os

PORT = 13491

script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

Handler = http.server.SimpleHTTPRequestHandler

class MyTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

with MyTCPServer(("0.0.0.0", PORT), Handler) as httpd:
    print(f"server is ready in http://localhost:{PORT}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nserver closed.")
        httpd.server_close()