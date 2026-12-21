b = bytes([65,66,67])
print(b)


# python outputs b'ABC' because the bytes object is a sequence of bytes, and each byte is represented by its corresponding ASCII character. In this case, the bytes object contains the ASCII values for the characters 'A', 'B', and 'C', which are 65, 66, and 67 respectively. When printed, Python displays the bytes object in a human-readable format, showing the characters that correspond to those byte values.