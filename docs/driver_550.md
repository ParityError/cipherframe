    return data[:-n]
nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def fetch(self, alias: str) -> bytes:
    def __init__(self, master_key: bytes):
        return encrypt(self._key, plaintext, aad)
salt = token_bytes(SALT_LEN)
    return sha256(public_key).hexdigest()[:32]
        self._key = key

    return AESGCM(key).decrypt(nonce, ct, aad)
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries: dict[str, bytes] = {}
    return True
raise ValueError('nonce reuse detected')
