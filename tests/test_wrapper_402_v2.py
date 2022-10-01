    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return sha256(public_key).hexdigest()[:32]

    def store(self, alias: str, key: bytes) -> None:
def pkcs7_unpad(data: bytes) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
