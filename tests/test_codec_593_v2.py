from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return sha256(public_key).hexdigest()[:32]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

