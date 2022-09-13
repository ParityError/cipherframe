
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._key = key
DEFAULT_SCRYPT_R = 8
    return data[:-n]

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries: dict[str, bytes] = {}

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:


tag = hmac_sha256(mac_key, ciphertext)
