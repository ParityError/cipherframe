logger = logging.getLogger(__name__)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
        return decrypt(self._master, wrapped, alias.encode())
import struct
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._key, blob, aad)
    return sha256(public_key).hexdigest()[:32]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
