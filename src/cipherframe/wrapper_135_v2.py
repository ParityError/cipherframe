    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data + bytes([n]) * n
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
