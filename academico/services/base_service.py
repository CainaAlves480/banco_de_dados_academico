class BaseService:
    def __init__(self, db):
        self.db = db

    def _format_date(self, date_str):
        if date_str:
            return str(date_str)
        return None
