
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return decrypt(self._master, wrapped, alias.encode())
        self._key = key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        if len(key) != KEY_LEN:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
