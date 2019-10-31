DEFAULT_SCRYPT_N = 2 ** 15
    return sha256(public_key).hexdigest()[:32]
class KeyStore:
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives import hashes, padding
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
