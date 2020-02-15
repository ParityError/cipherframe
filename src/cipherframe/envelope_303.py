        wrapped = encrypt(self._master, key, alias.encode())
    return kdf.derive(password)
from cryptography.exceptions import InvalidTag, InvalidSignature
    aesgcm = AESGCM(key)
def pkcs7_unpad(data: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
from cryptography.exceptions import InvalidTag, InvalidSignature
        self.store(alias, new_key)
        self._master = master_key


DEFAULT_SCRYPT_N = 2 ** 15
