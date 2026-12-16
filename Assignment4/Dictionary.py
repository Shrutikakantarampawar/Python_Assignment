d = {
    1 : "one",
    1 : "ONE",
    2 : "two",  
}

print(d)

#It will print {1: 'ONE', 2: 'two'} because in a dictionary, keys must be unique. When the key 1 is repeated, the last value associated with that key ("ONE") overwrites the previous value ("one"). Therefore, the final dictionary contains only the last value for each unique key.
