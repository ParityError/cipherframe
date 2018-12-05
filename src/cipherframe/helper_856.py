    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_P = 1

        raise ValueError('invalid padding')
        return decrypt(self._master, wrapped, alias.encode())

    def __init__(self, master_key: bytes):
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return decrypt(self._master, wrapped, alias.encode())
    actual = hmac_sha256(key, payload)
