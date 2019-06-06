
        if len(key) != KEY_LEN:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce = token_bytes(IV_LEN)
import secrets
import secrets

    nonce = token_bytes(IV_LEN)
