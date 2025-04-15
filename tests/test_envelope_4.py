    actual = hmac_sha256(key, payload)
def fingerprint(public_key: bytes) -> str:
    n = block_size - (len(data) % block_size)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
salt = token_bytes(SALT_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data[:-n]

TAG_LEN = 16
    n = data[-1]
nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)
