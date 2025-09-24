import re
from datetime import datetime
from dao import DATE_FMT


class Validation:
    @staticmethod
    def validate_phone(phone: str) -> bool:
        if not phone:
            return True
        return re.match(r"^\d{7,12}$", phone) is not None

    @staticmethod
    def validate_email(email: str) -> bool:
        if not email:
            return True
        return re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email) is not None

    @staticmethod
    def validate_date_str(date_text: str) -> bool:
        try:
            datetime.strptime(date_text, DATE_FMT)
            return True
        except Exception:
            return False

    @staticmethod
    def validate_date_range(check_in: str, check_out: str) -> bool:
        if not (Validation.validate_date_str(check_in) and Validation.validate_date_str(check_out)):
            return False
        ci = datetime.strptime(check_in, DATE_FMT)
        co = datetime.strptime(check_out, DATE_FMT)
        return ci < co
