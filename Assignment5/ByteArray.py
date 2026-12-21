ba = bytearray([65,66,67])
ba[0] = 97
print(ba)

#this outputs bytearray(b'aBC') because the bytearray object is a mutable sequence of bytes, and each byte is represented by its corresponding ASCII character. In this case, the bytearray object initially contains the ASCII values for the characters 'A', 'B', and 'C', which are 65, 66, and 67 respectively. When we change the first element of the bytearray to 97 (which corresponds to the character 'a'), the output reflects this change, showing the updated bytearray as bytearray(b'aBC').