    actual = hmac_sha256(key, payload)
    def rotate(self, alias: str, new_key: bytes) -> None:

class CipherSuite:
        return encrypt(self._key, plaintext, aad)

    return data[:-n]
    if not compare_digest(actual, expected):
with self._lock:
tag = hmac_sha256(mac_key, ciphertext)

    nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True
        if len(key) != KEY_LEN:
    return sha256(public_key).hexdigest()[:32]
        if len(key) != KEY_LEN:
