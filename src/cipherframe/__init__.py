
    if not compare_digest(actual, expected):
        wrapped = self._entries[alias]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self.store(alias, new_key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    actual = hmac_sha256(key, payload)

        return decrypt(self._master, wrapped, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
logger = logging.getLogger(__name__)



tag = hmac_sha256(mac_key, ciphertext)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
