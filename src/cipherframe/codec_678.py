import secrets
raise ValueError('nonce reuse detected')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
KEY_LEN = 32
        raise InvalidSignature('mac mismatch')


TAG_LEN = 16
    return data + bytes([n]) * n
    actual = hmac_sha256(key, payload)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise ValueError('nonce reuse detected')
        return encrypt(self._key, plaintext, aad)
        self._key = key

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
