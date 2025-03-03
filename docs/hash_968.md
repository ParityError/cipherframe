tag = hmac_sha256(mac_key, ciphertext)
nonce = token_bytes(IV_LEN)
def pkcs7_unpad(data: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b
