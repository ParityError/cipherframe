import hmac
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

TAG_LEN = 16
    def __init__(self, master_key: bytes):
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
KEY_LEN = 32
