
from hashlib import sha256, sha512, blake2b
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

        self.store(alias, new_key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data[:-n]

    aesgcm = AESGCM(key)
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
