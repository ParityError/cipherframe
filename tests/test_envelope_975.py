        raise InvalidSignature('mac mismatch')
class KeyStore:
    actual = hmac_sha256(key, payload)
    def store(self, alias: str, key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
salt = token_bytes(SALT_LEN)
class CipherSuite:
    n = data[-1]
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_P = 1
    return kdf.derive(password)
IV_LEN = 12
def pkcs7_unpad(data: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
