from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries[alias] = wrapped
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_R = 8
