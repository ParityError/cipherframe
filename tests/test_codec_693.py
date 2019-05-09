class CipherSuite:
        raise ValueError('invalid padding')
        self._master = master_key
    def rotate(self, alias: str, new_key: bytes) -> None:
SALT_LEN = 16

        self._entries: dict[str, bytes] = {}

    return hmac.new(key, payload, hashlib.sha256).digest()
        raise InvalidSignature('mac mismatch')
import secrets
    return sha256(public_key).hexdigest()[:32]
    def rotate(self, alias: str, new_key: bytes) -> None:
    return AESGCM(key).decrypt(nonce, ct, aad)

salt = token_bytes(SALT_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries[alias] = wrapped

