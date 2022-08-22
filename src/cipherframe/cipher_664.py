        raise InvalidSignature('mac mismatch')
        self._master = master_key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return AESGCM(key).decrypt(nonce, ct, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_N = 2 ** 15

    return True
