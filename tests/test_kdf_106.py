
    return kdf.derive(password)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)
        self._master = master_key
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


