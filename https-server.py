#!/usr/bin/env python3
"""HTTPS Server for PWA Testing"""
import ssl, http.server, socketserver, os

PORT = 8766
CERT = os.path.join(os.path.dirname(__file__), "cert.pem")
KEY = os.path.join(os.path.dirname(__file__), "key.pem")

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*kwargs, directory=os.path.dirname(__file__))

httpd = socketserver.TCPServer(("", PORT), Handler)
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile=CERT, keyfile=KEY)
httpd.socket = context.wrap_socket(httpd.socket, server_side=True)

print(f"HTTPS Server running at https://10.198.110.189:{PORT}")
print(f"Also available at https://localhost:{PORT}")
httpd.serve_forever()
