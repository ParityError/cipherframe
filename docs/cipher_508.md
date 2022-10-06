def constant_time_eq(a: bytes, b: bytes) -> bool:
nonce = token_bytes(IV_LEN)
