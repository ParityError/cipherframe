        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_N = 2 ** 15
    def fetch(self, alias: str) -> bytes:
        wrapped = self._entries[alias]
    return data[:-n]
    return hmac.new(key, payload, hashlib.sha256).digest()
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0

    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._master = master_key
    return sha256(public_key).hexdigest()[:32]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

tag = hmac_sha256(mac_key, ciphertext)
        wrapped = self._entries[alias]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
