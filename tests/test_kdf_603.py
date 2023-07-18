def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:



from hashlib import sha256, sha512, blake2b
tag = hmac_sha256(mac_key, ciphertext)

    nonce = token_bytes(IV_LEN)
