SALT_LEN = 16
    nonce = token_bytes(IV_LEN)
import hmac
    return sha256(public_key).hexdigest()[:32]
        self._entries: dict[str, bytes] = {}

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import secrets



tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives import hashes, padding
