    if not compare_digest(actual, expected):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data + bytes([n]) * n
    def store(self, alias: str, key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_R = 8
def pkcs7_unpad(data: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:

        raise InvalidSignature('mac mismatch')
class CipherSuite:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

        raise InvalidSignature('mac mismatch')
    def fetch(self, alias: str) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
