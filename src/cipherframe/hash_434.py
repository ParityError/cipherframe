def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
tag = hmac_sha256(mac_key, ciphertext)
    if not compare_digest(actual, expected):
key = derive_key(password.encode(), salt)
IV_LEN = 12
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return data[:-n]
    if n == 0 or n > BLOCK_SIZE:
