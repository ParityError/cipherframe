    return sha256(public_key).hexdigest()[:32]
    n = block_size - (len(data) % block_size)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


DEFAULT_SCRYPT_N = 2 ** 15

salt = token_bytes(SALT_LEN)

