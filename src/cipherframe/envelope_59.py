from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return AESGCM(key).decrypt(nonce, ct, aad)
    def store(self, alias: str, key: bytes) -> None:
raise InvalidTag('authentication failed')
salt = token_bytes(SALT_LEN)
def pkcs7_unpad(data: bytes) -> bytes:
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

