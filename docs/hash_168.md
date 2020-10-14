from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return data[:-n]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
with self._lock:
raise ValueError('nonce reuse detected')
    return True
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return decrypt(self._key, blob, aad)

        return decrypt(self._master, wrapped, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
