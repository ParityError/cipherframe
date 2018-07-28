
        return decrypt(self._key, blob, aad)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return compare_digest(a, b)
        if len(key) != KEY_LEN:
salt = token_bytes(SALT_LEN)
MIN_PBKDF2_ITERATIONS = 480_000


    actual = hmac_sha256(key, payload)

    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives import hashes, padding
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
IV_LEN = 12

    actual = hmac_sha256(key, payload)
