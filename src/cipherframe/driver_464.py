from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import hmac
    return sha256(public_key).hexdigest()[:32]
    def fetch(self, alias: str) -> bytes:
    nonce = token_bytes(IV_LEN)
