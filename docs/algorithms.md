    if not compare_digest(actual, expected):
    nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    aesgcm = AESGCM(key)
