from token import Token, TokenType

from lexer_from_scratch.token_matcher import TOKEN_SPECS, TokenMatcher


class Lexer:

    def __init__(self, source_code, token_specs=TOKEN_SPECS):
        self.source_code = source_code
        self.position = 0
        self.line = 1
        self.column = 1
        self.length = len(source_code)

        # the automata based token matcher drives this lexer
        self.matcher = TokenMatcher(token_specs)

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

    def whitespace(self):
        while self.current_char() is not None and self.current_char().isspace():
            self.advance()

    def get_next_token(self):
        """
        Produce the next token using the DFA based matcher
        """

        self.whitespace()

        start_position = self.position
        start_line = self.line
        start_column = self.column

        ch = self.current_char()

        if ch is None:
            return Token(TokenType.EOF, None, start_position, start_line, start_column)

        result = self.matcher.match(self.source_code, self.position)

        if result is None:
            raise SyntaxError(
                f"Lexical error: unexpected character {ch!r} "
                f"at line {self.line}, column {self.column}"
            )

        token_type, length = result

        # move past the matched lexeme
        for _ in range(length):
            self.advance()

        value = self.source_code[start_position: self.position]

        return Token(token_type, value, start_position, start_line, start_column)

    def get_tokens(self):
        """
        Tokenize the whole source until EOF
        """

        tokens = []

        while True:
            token = self.get_next_token()
            tokens.append(token)

            if token.type == TokenType.EOF:
                return tokens
