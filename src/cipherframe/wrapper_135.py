    if n == 0 or n > BLOCK_SIZE:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hmac
SALT_LEN = 16
    return kdf.derive(password)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
        wrapped = encrypt(self._master, key, alias.encode())
    actual = hmac_sha256(key, payload)

BLOCK_SIZE = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise InvalidSignature('mac mismatch')
        return decrypt(self._key, blob, aad)
    nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
tag = hmac_sha256(mac_key, ciphertext)

