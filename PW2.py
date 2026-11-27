def is_letter(c):
    return ('a' <= c <= 'z') or ('A' <= c <= 'Z')
def is_digit(c):
    return '0' <= c <= '9'
def is_identifier_char(c):
    return is_letter(c) or is_digit(c) or c == '_'
def recognize_identifier(source, start):
    state = "q0"
    i = start
    while i < len(source):
        c = source[i]
        if state == "q0":
            if is_letter(c) or c == '_':
                state = "q1"
                i += 1
            else:
                return None
        elif state == "q1":
            if is_identifier_char(c):
                state = "q1"
                i += 1
            else:
                break
    if state == "q1":
        return i
    return None
def recognize_number(source, start):
    state = "q0"
    i = start
    last_accept = None
    last_type = None
    while i < len(source):
        c = source[i]
        if state == "q0":
            if is_digit(c):
                state = "q1"
                i += 1
                last_accept = i
                last_type = "INTEGER"
            else:
                return None
        elif state == "q1":
            if is_digit(c):
                state = "q1"
                i += 1
                last_accept = i
                last_type = "INTEGER"
            elif c == '.':
                state = "q2"
                i += 1
            else:
                break
        elif state == "q2":
            if is_digit(c):
                state = "q3"
                i += 1
                last_accept = i
                last_type = "REAL"
            else:
                break
        elif state == "q3":
            if is_digit(c):
                state = "q3"
                i += 1
                last_accept = i
                last_type = "REAL"
            else:
                break
    if last_accept is not None:
        return last_accept, last_type
    return None
KEYWORDS = {
    "if": "IF",
    "else": "ELSE",
    "double": "DOUBLE",
    "int": "INT",
    "float": "FLOAT"
}
OPERATORS = [
    "==", "!=", "<=", ">=",
    "+", "-", "*", "/", "<", ">"
]
ASSIGNMENT = "="
SEPARATORS = [
    ";", ",", "(", ")", "{", "}"
]
def lexical_analysis_fa(source_code):
    tokens = []
    errors = []
    i = 0
    n = len(source_code)
    while i < n:
        c = source_code[i]
        if c in " \t\n\r":
            i += 1
            continue
        if is_letter(c) or c == '_':
            end = recognize_identifier(source_code, i)
            lexeme = source_code[i:end]
            token_type = KEYWORDS.get(
                lexeme, "IDENTIFIER"
            )
            tokens.append(
                (token_type, lexeme, i + 1)
            )
            i = end
            continue
        if is_digit(c):
            result = recognize_number(source_code, i)
            if result is not None:
                end, token_type = result
                lexeme = source_code[i:end]
                tokens.append(
                    (token_type, lexeme, i + 1)
                )
                i = end
                continue
        if i + 1 < n:
            two_chars = source_code[i:i+2]
            if two_chars in ["==", "!=", "<=", ">="]:
                tokens.append(
                    ("OPERATOR", two_chars, i + 1)
                )
                i += 2
                continue
        if c in "+-*/<>":
            tokens.append(
                ("OPERATOR", c, i + 1)
            )
            i += 1
            continue
        if c == "=":
            tokens.append(
                ("ASSIGNMENT", c, i + 1)
            )
            i += 1
            continue
        if c in SEPARATORS:
            tokens.append(
                ("SEPARATOR", c, i + 1)
            )
            i += 1
            continue
        errors.append(
            (c, i + 1)
        )
        tokens.append(
            ("INVALID", c, i + 1)
        )
        i += 1
    return tokens, errors
source_code = """
int total = 25;
float average = 3.5;
double price = 12.5;

if (total >= 10) {
    total = total + 1;
}
else {
    total = 0;
}
@ 
"""
tokens, errors = lexical_analysis_fa(source_code)
print("\n========== TOKENS ==========\n")
print(f"{'TYPE':<15} {'LEXEME':<15} {'POSITION'}")
print("-" * 45)
for token_type, lexeme, position in tokens:
    print(
        f"{token_type:<15} {lexeme:<15} {position}"
    )
print("\n========== ERRORS ==========\n")
if errors:
    for char, position in errors:
        print(f"Invalid character '{char}' at position {position}")
else:
    print("No errors found.")