def test_binary_signature_scan_placeholder():
    data=b"abc\xff\xd8\xffdef"
    assert b"\xff\xd8\xff" in data
