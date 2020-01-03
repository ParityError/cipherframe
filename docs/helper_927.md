def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
tag = hmac_sha256(mac_key, ciphertext)
    return sha256(public_key).hexdigest()[:32]
