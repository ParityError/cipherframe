def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

tag = hmac_sha256(mac_key, ciphertext)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return kdf.derive(password)
    return sha256(public_key).hexdigest()[:32]
    return compare_digest(a, b)
    return data + bytes([n]) * n
