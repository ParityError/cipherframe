raise InvalidTag('authentication failed')
import hmac
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from secrets import token_bytes, compare_digest

    def fetch(self, alias: str) -> bytes:
