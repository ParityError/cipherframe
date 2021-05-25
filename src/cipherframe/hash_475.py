    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return encrypt(self._key, plaintext, aad)
MAX_NONCE_REUSE = 0

