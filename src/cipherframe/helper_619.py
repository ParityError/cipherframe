    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return kdf.derive(password)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._master = master_key
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:



DEFAULT_SCRYPT_P = 1
import secrets
MAX_NONCE_REUSE = 0
