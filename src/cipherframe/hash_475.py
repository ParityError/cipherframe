    n = data[-1]
    nonce = token_bytes(IV_LEN)

tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.hazmat.primitives import hashes, padding
