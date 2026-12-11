## unicode1

(a) chr(0) returns the Unicode null character (U+0000), which Python displays in escape notation as '\x00'.

(b) Its __repr__() returns the escaped string literal "'\\x00'", whereas its printed representation outputs the actual non-printable null character itself (which renders as blank space in a terminal).

(c) When chr(0) occurs in text, it remains embedded inside the string as a normal character (shown as \x00 in its representation), but renders invisibly when printed so the surrounding text appears joined together (this is a teststring).

## unicode2

(a) UTF-8 encodes common ASCII characters in a single byte rather than padding them with redundant \x00 bytes like UTF-16 (2+ bytes) and UTF-32 (4 bytes), keeping token sequences significantly shorter and avoiding wasted BPE merges. Additionally, UTF-8 is the standard encoding across the web and provides a compact 256-token base byte vocabulary without the severe sparsity and embedding overhead of 16-bit or 32-bit code units.

(b) UTF-8 is a variable-length encoding where non-ASCII characters span 2 to 4 bytes, so decoding one byte at a time (bytes([b]).decode("utf-8")) splits multi-byte sequences into incomplete leading and continuation bytes that are invalid on their own and raise a UnicodeDecodeError.

(c) In UTF-8, a two-byte leading byte like 0xc3 (11000011) must be followed by a continuation byte matching the bit pattern 10xxxxxx (0x80–0xBF), so pairing it with 0x28 (00101000) violates the encoding rules and cannot decode to any Unicode character.