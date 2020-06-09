from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_R = 8
nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    return kdf.derive(password)
        wrapped = self._entries[alias]

IV_LEN = 12
        self._entries: dict[str, bytes] = {}
nonce = token_bytes(IV_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce = token_bytes(IV_LEN)
TAG_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
