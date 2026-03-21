from cryptography.exceptions import InvalidTag, InvalidSignature
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return hmac.new(key, payload, hashlib.sha256).digest()

SALT_LEN = 16
        self.store(alias, new_key)


        raise ValueError('invalid padding')
    nonce = token_bytes(IV_LEN)
