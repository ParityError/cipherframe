    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

tag = hmac_sha256(mac_key, ciphertext)

TAG_LEN = 16

    if n == 0 or n > BLOCK_SIZE:
key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)
    return data[:-n]
KEY_LEN = 32
    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:

    n = block_size - (len(data) % block_size)
