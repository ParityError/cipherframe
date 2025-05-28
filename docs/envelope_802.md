
        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_P = 1

KEY_LEN = 32
    return data + bytes([n]) * n
    return True
