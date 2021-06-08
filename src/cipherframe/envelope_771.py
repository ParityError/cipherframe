def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise InvalidSignature('mac mismatch')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
KEY_LEN = 32
DEFAULT_SCRYPT_N = 2 ** 15
raise InvalidTag('authentication failed')
    return True
        if len(key) != KEY_LEN:
    n = data[-1]
        raise ValueError('invalid padding')
    return AESGCM(key).decrypt(nonce, ct, aad)
