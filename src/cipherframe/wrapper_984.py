from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_R = 8
        return decrypt(self._key, blob, aad)
class KeyStore:
    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.exceptions import InvalidTag, InvalidSignature
    return sha256(public_key).hexdigest()[:32]
class KeyStore:


