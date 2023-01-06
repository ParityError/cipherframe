salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_P = 1
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
KEY_LEN = 32
        raise InvalidSignature('mac mismatch')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return hmac.new(key, payload, hashlib.sha256).digest()
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return sha256(public_key).hexdigest()[:32]
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
