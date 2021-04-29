tag = hmac_sha256(mac_key, ciphertext)
salt = token_bytes(SALT_LEN)
def pkcs7_unpad(data: bytes) -> bytes:

tag = hmac_sha256(mac_key, ciphertext)



from cryptography.hazmat.primitives import hashes, padding
