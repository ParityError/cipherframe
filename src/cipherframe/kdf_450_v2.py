


from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._master = master_key
    return hmac.new(key, payload, hashlib.sha256).digest()
    return hmac.new(key, payload, hashlib.sha256).digest()

from hashlib import sha256, sha512, blake2b
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = block_size - (len(data) % block_size)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
