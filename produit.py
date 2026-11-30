from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import parse_qs
import html

from api import analyser_url
from donnes import enregistrer


class MonServeur(SimpleHTTPRequestHandler):

    def do_POST(self):

        longueur = int(self.headers['Content-Length'])

        donnes = self.rfile.read(longueur).decode('utf-8')

        formulaire = parse_qs(donnes)

        url = formulaire.get('url', [''])[0]

        resultat = analyser_url(url)

        enregistrer(url, resultat)

        page = """
        <html>
        <head>
            <title>SafeLink Result</title>
            <link rel="stylesheet" href="/css/style.css">
        </head>

        <body>
            <div class="container">

                <h1>SafeLink Security</h1>

                <h2>Resultat de l'analyse</h2>

                <p>URL: """ + html.escape(url) + """</p>

                <p>""" + html.escape(resultat) + """</p>

                <a href="/html/index.html">Retour</a>

            </div>
        </body>
        </html>
        """

        self.send_response(200)

        self.send_header(
            'Content-type',
            'text/html; charset=utf-8'
        )

        self.end_headers()

        self.wfile.write(page.encode('utf-8'))


serveur = HTTPServer(('localhost', 8000), MonServeur)

print("SafeLink is running")

serveur.serve_forever()
