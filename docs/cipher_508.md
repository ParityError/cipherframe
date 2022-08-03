from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_R = 8
nonce = token_bytes(IV_LEN)
