tag = hmac_sha256(mac_key, ciphertext)
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    aesgcm = AESGCM(key)
    def fetch(self, alias: str) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
raise InvalidTag('authentication failed')

SALT_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:

        wrapped = encrypt(self._master, key, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
