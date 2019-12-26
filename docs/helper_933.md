nonce = token_bytes(IV_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return compare_digest(a, b)
        if len(key) != KEY_LEN:
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, master_key: bytes):
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
        self._master = master_key

            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_R = 8
