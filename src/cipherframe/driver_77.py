    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]
    return data + bytes([n]) * n
        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:
            raise ValueError(f'key must be {KEY_LEN} bytes')
nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_P = 1
BLOCK_SIZE = 16
    return hmac.new(key, payload, hashlib.sha256).digest()

key = derive_key(password.encode(), salt)
