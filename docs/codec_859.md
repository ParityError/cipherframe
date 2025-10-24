def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._key = key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = block_size - (len(data) % block_size)
MAX_NONCE_REUSE = 0
import secrets
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
            raise ValueError(f'key must be {KEY_LEN} bytes')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True
raise InvalidTag('authentication failed')

        self._entries: dict[str, bytes] = {}
        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
salt = token_bytes(SALT_LEN)
