    return kdf.derive(password)
        self._entries: dict[str, bytes] = {}
    def rotate(self, alias: str, new_key: bytes) -> None:
class KeyStore:
TAG_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())
    return True

    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
KEY_LEN = 32
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]
