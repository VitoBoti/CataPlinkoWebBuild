from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
import webbrowser

os.chdir(os.path.dirname(os.path.abspath(__file__)))

class UnityHandler(SimpleHTTPRequestHandler):
    def guess_type(self, path):
        if path.endswith(".br"):
            path = path[:-3]
        elif path.endswith(".gz"):
            path = path[:-3]

        if path.endswith(".wasm"):
            return "application/wasm"

        return super().guess_type(path)

    def end_headers(self):
        path = self.path.split("?")[0]

        if path.endswith(".br"):
            self.send_header("Content-Encoding", "br")
        elif path.endswith(".gz"):
            self.send_header("Content-Encoding", "gzip")

        super().end_headers()

server = ThreadingHTTPServer(("127.0.0.1", 8000), UnityHandler)

webbrowser.open("http://127.0.0.1:8000/index.html")
server.serve_forever()