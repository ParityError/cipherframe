def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.backends import default_backend
    return kdf.derive(password)
    return AESGCM(key).decrypt(nonce, ct, aad)
    if n == 0 or n > BLOCK_SIZE:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
        self._master = master_key
def pkcs7_unpad(data: bytes) -> bytes:
