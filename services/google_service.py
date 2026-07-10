import gspread
from google.oauth2.service_account import Credentials


class GoogleService:

    def __init__(self, credenciales, url_sheet):

        scope = [
            "https://www.googleapis.com/auth/spreadsheets"
        ]

        creds = Credentials.from_service_account_file(
            credenciales,
            scopes=scope
        )

        client = gspread.authorize(creds)

        self.sheet = client.open_by_url(url_sheet).sheet1

    # ----------------------------------------------------

    def registrar(self, filas):

        if not filas:
            return 0

        fila_inicio = len(self.sheet.col_values(1)) + 1

        rango = f"A{fila_inicio}:G{fila_inicio + len(filas)-1}"

        self.sheet.update(
            range_name=rango,
            values=filas,
            value_input_option="USER_ENTERED"
        )

        return len(filas)