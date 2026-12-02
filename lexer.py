from token import Token, TokenType


KEYWORDS = {"int", "float", "if", "else", "while", "return"}


class Lexer:

    def __init__(self, source_code):
        self.source_code = source_code
        self.position = 0
        self.line = 1
        self.column = 1
        self.length = len(source_code)


    def current_char(self):
        if self.position >= self.length:
            return None
        return self.source_code[self.position]

    def advance(self):
        ch = self.current_char()

        if ch is None:
            return

        self.position += 1

        if ch == "\n":
            self.line += 1
            self.column = 1
        else:
            self.column += 1

    def next_char(self):
        if self.position + 1 >= self.length:
            return None
        return self.source_code[self.position + 1]

    def read_identifier(self):
        start_position = self.position

        while(self.current_char() is not None and (self.current_char().isalnum() or self.current_char() == "_")):
            self.advance()
        value = self.source_code[start_position: self.position]

        return value

    def scan_identifier(self):
        start_position = self.position
        start_line = self.line
        start_column = self.column

        word = self.read_identifier()

        if word in KEYWORDS:
            token_type = TokenType.KEYWORD
        else:
            token_type = TokenType.IDENTIFIER

        return Token(
            token_type,
            word,
            start_position,
            start_line,
            start_column
        )


    def read_number(self):
        start_position = self.position
        start_line = self.line
        start_column = self.column

        while(self.current_char() is not None and self.current_char().isdigit()):
            self.advance()

        value  = self.source_code[start_position: self.position]
        return Token(TokenType.NUMBER, value, self.position, self.line, self.column)

    def scan_operator(self):
        start_position = self.position
        start_line = self.line
        start_column = self.column

        ch = self.current_char()
        next_ch = self.next_char()

        operators = {
            "+": TokenType.PLUS,
            "-": TokenType.MINUS,
            "*": TokenType.MULTIPLY,
            "/": TokenType.DIVIDE,
            "=": TokenType.ASSIGN,
            ">": TokenType.GREATER,
            "<": TokenType.LESS
        }

        token_type = operators.get(ch)

        if token_type is not None:
            self.advance()
            return Token(token_type, ch, start_position, self.line, self.column)

        return None

    def scan_separator(self):
        startpoistion = self.position

        ch = self.current_char()

        separators = {
            "(": TokenType.LPAREN,
            ")": TokenType.RPAREN,
            "{": TokenType.LBRACE,
            "}": TokenType.RBRACE,
            ";": TokenType.SEMICOLON,
            ",": TokenType.COMMA
        }

        token_type = separators.get(ch)

        if token_type is not None:
            self.advance()
            return Token(token_type, ch, startpoistion, self.line, self.column)

        return None

    def whitespace(self):
        while self.current_char() is not None and self.current_char().isspace():
            self.advance()

    def get_next_token(self):
        self.whitespace()

        ch = self.current_char()

        if ch is None:
            return Token(TokenType.EOF, None, self.position)

        if ch.isalpha() or ch == "_":
            return self.scan_identifier()

        if ch.isdigit():
            return self.read_number()

        if ch in "-+*/=<>":
            return self.scan_operator()

        if ch in "(){};,":
            return self.scan_separator()

        raise SyntaxError(
    f"Lexical error: unexpected character {ch!r} "
    f"at line {self.line}, column {self.column}"
)


