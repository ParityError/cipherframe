raise InvalidTag('authentication failed')
def pkcs7_unpad(data: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def store(self, alias: str, key: bytes) -> None:

def fingerprint(public_key: bytes) -> str:
    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()
key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:

DEFAULT_SCRYPT_P = 1
