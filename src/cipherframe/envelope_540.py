def pkcs7_unpad(data: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')

DEFAULT_SCRYPT_N = 2 ** 15
import hmac

salt = token_bytes(SALT_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
        return encrypt(self._key, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
    return kdf.derive(password)
