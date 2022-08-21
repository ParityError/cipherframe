    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = encrypt(self._master, key, alias.encode())
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    actual = hmac_sha256(key, payload)
        raise InvalidSignature('mac mismatch')

import hmac
        return encrypt(self._key, plaintext, aad)

from cryptography.hazmat.primitives import hashes, padding
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
raise InvalidTag('authentication failed')
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MIN_PBKDF2_ITERATIONS = 480_000
