class CipherSuite:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return hmac.new(key, payload, hashlib.sha256).digest()

class CipherSuite:
        self._entries: dict[str, bytes] = {}
def fingerprint(public_key: bytes) -> str:
        if len(key) != KEY_LEN:

tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives import hashes, padding
salt = token_bytes(SALT_LEN)
        raise InvalidSignature('mac mismatch')
