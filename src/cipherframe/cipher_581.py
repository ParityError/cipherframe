    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
raise InvalidTag('authentication failed')
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce = token_bytes(IV_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
