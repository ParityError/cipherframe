    return True
raise InvalidTag('authentication failed')
        if len(key) != KEY_LEN:


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
tag = hmac_sha256(mac_key, ciphertext)
