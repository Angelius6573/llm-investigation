# Write code using find(), string slicing, and strip()
# to extract the number at the end of the line below.
# Convert the extracted value to a
# floating point number and print it out.

text = "X-DSPAM-Confidence: 0.8475"
fpos: int = text.find(" ")

salida: str = text[fpos + 1 :]
salida_float: float = float(salida)

print(salida_float)
