import re
from . import Parser, BlockState

# Import tokens in module namespace
from .tokens import (
    CommentToken,
    StringToken,
    UnterminatedStringToken,
    IdentifierToken,
    NonIdentifierToken,
    KeywordToken,
    BuiltinsToken,
    InstanceToken,
    NumberToken,
    FunctionNameToken,
    ClassNameToken,
    TodoCommentToken,
    OpenParenToken,
    CloseParenToken,
    IllegalToken,
)

# Keywords sets

# Source: import keyword; keyword.kwlist (Python 2.7)
python2Keywords = set(
    [
        "and",
        "as",
        "assert",
        "break",
        "class",
        "continue",
        "def",
        "del",
        "elif",
        "else",
        "except",
        "exec",
        "finally",
        "for",
        "from",
        "global",
        "if",
        "import",
        "in",
        "is",
        "lambda",
        "not",
        "or",
        "pass",
        "print",
        "raise",
        "return",
        "try",
        "while",
        "with",
        "yield",
    ]
)

# Source: import keyword; keyword.kwlist (Python 3.12)
python3Keywords = set(
    [
        "False",
        "None",
        "True",
        "and",
        "as",
        "assert",
        "break",
        "class",
        "continue",
        "def",
        "del",
        "elif",
        "else",
        "except",
        "finally",
        "for",
        "from",
        "global",
        "if",
        "import",
        "in",
        "is",
        "lambda",
        "nonlocal",
        "not",
        "or",
        "pass",
        "raise",
        "return",
        "try",
        "while",
        "with",
        "yield",
        "async",
        "await",
    ]
)

# Merge the two sets to get a general Python keyword list
pythonKeywords = python2Keywords | python3Keywords

# Builtins sets

# Source: dir (__builtins__) (Python 2.7.12)
python2Builtins = set(
    [
        "ArithmeticError",
        "AssertionError",
        "AttributeError",
        "BaseException",
        "BufferError",
        "BytesWarning",
        "DeprecationWarning",
        "EOFError",
        "Ellipsis",
        "EnvironmentError",
        "Exception",
        "False",
        "FloatingPointError",
        "FutureWarning",
        "GeneratorExit",
        "IOError",
        "ImportError",
        "ImportWarning",
        "IndentationError",
        "IndexError",
        "KeyError",
        "KeyboardInterrupt",
        "LookupError",
        "MemoryError",
        "NameError",
        "None",
        "NotImplemented",
        "NotImplementedError",
        "OSError",
        "OverflowError",
        "PendingDeprecationWarning",
        "ReferenceError",
        "RuntimeError",
        "RuntimeWarning",
        "StandardError",
        "StopIteration",
        "SyntaxError",
        "SyntaxWarning",
        "SystemError",
        "SystemExit",
        "TabError",
        "True",
        "TypeError",
        "UnboundLocalError",
        "UnicodeDecodeError",
        "UnicodeEncodeError",
        "UnicodeError",
        "UnicodeTranslateError",
        "UnicodeWarning",
        "UserWarning",
        "ValueError",
        "Warning",
        "ZeroDivisionError",
        "__debug__",
        "__doc__",
        "__import__",
        "__name__",
        "__package__",
        "abs",
        "all",
        "any",
        "apply",
        "basestring",
        "bin",
        "bool",
        "buffer",
        "bytearray",
        "bytes",
        "callable",
        "chr",
        "classmethod",
        "cmp",
        "coerce",
        "compile",
        "complex",
        "copyright",
        "credits",
        "delattr",
        "dict",
        "dir",
        "divmod",
        "enumerate",
        "eval",
        "execfile",
        "exit",
        "file",
        "filter",
        "float",
        "format",
        "frozenset",
        "getattr",
        "globals",
        "hasattr",
        "hash",
        "help",
        "hex",
        "id",
        "input",
        "int",
        "intern",
        "isinstance",
        "issubclass",
        "iter",
        "len",
        "license",
        "list",
        "locals",
        "long",
        "map",
        "max",
        "memoryview",
        "min",
        "next",
        "object",
        "oct",
        "open",
        "ord",
        "pow",
        "print",
        "property",
        "quit",
        "range",
        "raw_input",
        "reduce",
        "reload",
        "repr",
        "reversed",
        "round",
        "set",
        "setattr",
        "slice",
        "sorted",
        "staticmethod",
        "str",
        "sum",
        "super",
        "tuple",
        "type",
        "unichr",
        "unicode",
        "vars",
        "xrange",
        "zip",
    ]
)

# Source: import builtins; dir(builtins) (Python 3.12)
# Note: Removed 'False', 'None', 'True'. They are keyword in Python 3
python3Builtins = set(
    [
        "ArithmeticError",
        "AssertionError",
        "AttributeError",
        "BaseException",
        "BaseExceptionGroup",
        "BlockingIOError",
        "BrokenPipeError",
        "BufferError",
        "BytesWarning",
        "ChildProcessError",
        "ConnectionAbortedError",
        "ConnectionError",
        "ConnectionRefusedError",
        "ConnectionResetError",
        "DeprecationWarning",
        "EOFError",
        "Ellipsis",
        "EncodingWarning",
        "EnvironmentError",
        "Exception",
        "ExceptionGroup",
        "FileExistsError",
        "FileNotFoundError",
        "FloatingPointError",
        "FutureWarning",
        "GeneratorExit",
        "IOError",
        "ImportError",
        "ImportWarning",
        "IndentationError",
        "IndexError",
        "InterruptedError",
        "IsADirectoryError",
        "KeyError",
        "KeyboardInterrupt",
        "LookupError",
        "MemoryError",
        "ModuleNotFoundError",
        "NameError",
        "NotADirectoryError",
        "NotImplemented",
        "NotImplementedError",
        "OSError",
        "OverflowError",
        "PendingDeprecationWarning",
        "PermissionError",
        "ProcessLookupError",
        "RecursionError",
        "ReferenceError",
        "ResourceWarning",
        "RuntimeError",
        "RuntimeWarning",
        "StopAsyncIteration",
        "StopIteration",
        "SyntaxError",
        "SyntaxWarning",
        "SystemError",
        "SystemExit",
        "TabError",
        "TimeoutError",
        "TypeError",
        "UnboundLocalError",
        "UnicodeDecodeError",
        "UnicodeEncodeError",
        "UnicodeError",
        "UnicodeTranslateError",
        "UnicodeWarning",
        "UserWarning",
        "ValueError",
        "Warning",
        "ZeroDivisionError",
        "_",
        "__build_class__",
        "__debug__",
        "__doc__",
        "__import__",
        "__loader__",
        "__name__",
        "__package__",
        "__spec__",
        "abs",
        "aiter",
        "all",
        "anext",
        "any",
        "ascii",
        "bin",
        "bool",
        "breakpoint",
        "bytearray",
        "bytes",
        "callable",
        "chr",
        "classmethod",
        "compile",
        "complex",
        "copyright",
        "credits",
        "delattr",
        "dict",
        "dir",
        "divmod",
        "enumerate",
        "eval",
        "exec",
        "exit",
        "filter",
        "float",
        "format",
        "frozenset",
        "getattr",
        "globals",
        "hasattr",
        "hash",
        "help",
        "hex",
        "id",
        "input",
        "int",
        "isinstance",
        "issubclass",
        "iter",
        "len",
        "license",
        "list",
        "locals",
        "map",
        "max",
        "memoryview",
        "min",
        "next",
        "object",
        "oct",
        "open",
        "ord",
        "pow",
        "print",
        "property",
        "quit",
        "range",
        "repr",
        "reversed",
        "round",
        "set",
        "setattr",
        "slice",
        "sorted",
        "staticmethod",
        "str",
        "sum",
        "super",
        "tuple",
        "type",
        "vars",
        "zip",
    ]
)


# Merge the two sets to get a general Python builtins list
pythonBuiltins = python2Builtins | python3Builtins

# Instance sets
python2Instance = set(["self"])

python3Instance = set(["self"])

pythonInstance = python2Instance | python3Instance


class MultilineStringToken(StringToken):
    """Characters representing a multi-line string."""

    defaultStyle = "fore:#7F0000"


class CellCommentToken(CommentToken):
    """Characters representing a cell separator comment: "##"."""

    defaultStyle = "bold:yes, underline:yes"


class FStringToken(StringToken):
    """Characters representing a formatted string literal (f-string)."""


class MultilineFStringToken(FStringToken):
    """Characters representing a formatted string literal (f-string) with
    triple quotes, which can span multiple lines."""

    defaultStyle = "fore:#7F0000"


class UnterminatedFStringToken(FStringToken, UnterminatedStringToken):
    """Characters belonging to an unterminated f-string."""

    defaultStyle = "underline:dotted"


class FStringOpenParenToken(OpenParenToken):
    """Opening curly brace of a replacement field in an f-string."""


class FStringCloseParenToken(CloseParenToken):
    """Closing curly brace of a replacement field in an f-string."""


# Notes on the BlockState value:
# The syntax highlighter carries only one interger over to the next
# line, so all context must be packed into it.
#
#   0        Nothing special: the line starts in normal code.
#   1        Inside a ''' multiline string (literal part).
#   2        Inside a """ multiline string (literal part).
#   3        Just after a "def" keyword (next identifier may be a function
#            name).
#   4        Just after a "class" keyword (next identifier may be a class
#            name).
#   5        Inside a '...' string line continued with a backslash.
#   6        Inside a "..." string line continued with a backslash.
#
# f-strings need more context (quote style + replacement-field nesting),
# so three further ranges are used (encoded by the _encode... helpers of
# PythonParser, decoded at the top of parseLine):
#
#   7-10     Literal part of an f-string continuing on the next line:
#            7 = ''', 8 = """, 9 = ' and 10 = " (both backslash-continued).
#   101-499  Inside a replacement field {...} of an f-string.
#            Encoded as:
#                100 + styleCode * 100 + braceDepth      (braceDepth <= 99)
#            e.g. f"""{x:{y   ->  100 + 3 * 100 + 2 = 402
#                 (triple-double quote, two enclosing braces).
#   >= 1000  A (multiline) string nested inside a field continues.
#            Encoded as  1000 + fieldState * 10 + nestedState
#            e.g. f"""{ '''abc  ->  1000 + 401 * 10 + 1 = 5011
#                 (field state 401 = triple-double quote, depth 1;
#                 nested ''' string state 1).
#
# The ranges are disjoint (field states end at 499; the smallest combined
# state is 1000 + 101 * 10 + 1 = 2011), which is what allows parseLine to
# dispatch on simple range checks.

# Quote styles that span more than one line
tripleQuotes = ("'''", '"""')

# Quote style of a plain string per block state (index = block state;
# states 1, 2 = multiline strings, 5, 6 = backslash line-continued)
stringStylesByState = ["", "'''", '"""', None, None, "'", '"']

# Block state of a continuing multiline string, by quote style
multilineStringStates = {"'''": 1, '"""': 2}

# Block states signalling that the literal part of an f-string continues on
# the next line, by quote style (see the "Block states" note above)
fStringContinuationStates = {"'''": 7, '"""': 8, "'": 9, '"': 10}
fStringContinuationStyles = {
    state: style for style, state in fStringContinuationStates.items()
}

# Quote-style codes used to pack the style into an f-string block state
fStringStyleCodes = {"'": 0, '"': 1, "'''": 2, '"""': 3}
fStringCodeToStyle = {code: style for style, code in fStringStyleCodes.items()}


stringLiteralPrefixes = frozenset("u|r|b|f|rb|br|rf|fr|t|rt|tr".split("|"))

# This regexp is used to find special stuff, such as comments, numbers and
# strings.
tokenProg = re.compile(
    "#|"  # Comment or
    + "("  # Begin of string group (group 1)
    + "("
    + "|".join(stringLiteralPrefixes)
    + ")?"  # (group 2)
    + "(\"\"\"|'''|\"|')"  # String start (triple quotes first, group 3)
    + ")|"  # End of string group
    + "([a-z0-9_]+)|"  # Identifiers/numbers (group 4) or
    + r"(\(|\[|\{)|"  # Opening parenthesis (gr 5)
    + r"(\)|\]|\})|"  # Closing parenthesis (gr 6)
    + "("
    + chr(160)  # non-breaking space (gr 7)
    + ")",
    re.IGNORECASE,
)


# For a given type of string ( ', " , ''' , """ ), get the RegExp
# program that matches the end. (^|[^\\]) means: start of the line
# or something that is not \ (since \ is supposed to escape the following
# quote) (\\\\)* means: any number of two slashes \\ since each slash will
# escape the next one
endProgs = {
    "'": re.compile(r"(^|[^\\])(\\\\)*'"),
    '"': re.compile(r'(^|[^\\])(\\\\)*"'),
    "'''": re.compile(r"(^|[^\\])(\\\\)*'''"),
    '"""': re.compile(r'(^|[^\\])(\\\\)*"""'),
}

# A string can also be line-continued with a backslash at the very end of a line.
# In that case one single or double quote sign can span more than a line.
stringLineContinuation = re.compile(r"(^|[^\\])(\\\\)*\\$")


class PythonParser(Parser):
    """Parser for Python in general."""

    _extensions = []
    _shebangKeywords = []
    # The list of keywords is overridden by the Python2/3 specific parsers
    _keywords = set()
    # The list of builtins and instances is overridden by the Python2/3 specific parsers
    _builtins = set()
    _instance = set()

    def _identifierState(self, identifier=None):
        """Given an identifier returns the identifier state:
        3 means the current identifier can be a function.
        4 means the current identifier can be a class.
        0 otherwise.

        This method enables storing the state during the line,
        and helps the Cython parser to reuse the Python parser's code.
        """
        if identifier is None:
            # Explicit get/reset
            try:
                state = self._idsState
            except Exception:
                state = 0
            self._idsState = 0
            return state
        elif identifier == "def":
            # Set function state
            self._idsState = 3
            return 3
        elif identifier == "class":
            # Set class state
            self._idsState = 4
            return 4
        else:
            # This one can be func or class, next one can't
            state = self._idsState
            self._idsState = 0
            return state

    @staticmethod
    def _consumeTokens(tokens, tokensForLine):
        """Append tokens to tokensForLine until a BlockState is found.

        Returns True if a BlockState was found (the line is finished and
        the block state carries over to the next line), False otherwise.
        """
        for token in tokens:
            tokensForLine.append(token)
            if isinstance(token, BlockState):
                return True
        return False

    @staticmethod
    def _endsWithPlainString(tokens):
        """Whether the last token of a chunk is a plain (non-f-string)
        string token, for which _findEndOfString must find the end of the
        string.

        (F-string tokens are complete: _parseFString already found the
        end of the f-string, or signalled its continuation.)
        """
        return isinstance(tokens[-1], StringToken) and not isinstance(
            tokens[-1], FStringToken
        )

    def parseLine(self, line, previousState=0):
        """Parse a line of Python code, returning a list of tokens.
        previousState is the state of the previous block, and is used
        to handle line continuation and multiline strings.
        """

        # Init
        pos = 0  # Position following the previous match

        tokensForLine = []

        # The block states that can be carried over from the previous
        # line are documented under "Notes on the BlockState value" at
        # the top of this module. The branches below handle each of
        # them.

        # Handle line continuation after def or class
        # identifierState is 3 or 4 if the previous identifier was 3 or 4
        if previousState == 3 or previousState == 4:
            self._identifierState({3: "def", 4: "class"}[previousState])
        else:
            self._identifierState(None)

        if previousState in (1, 2, 5, 6):
            # Continuation of a plain (multiline or line-continued) string
            if previousState <= 2:
                token = MultilineStringToken(line, 0, 0)
            else:
                token = StringToken(line, 0, 0)
            token._style = stringStylesByState[previousState]
            tokens = self._findEndOfString(line, token)
            # Process tokens
            if self._consumeTokens(tokens, tokensForLine):
                return tokensForLine
            pos = tokens[-1].end

        elif previousState in fStringContinuationStyles or 101 <= previousState <= 499:
            # Continuation of an f-string: either its literal part (states
            # 7-10) or a replacement field (states 101-499); see the
            # "Block states" npote at the top of this module
            if previousState in fStringContinuationStyles:
                style, braceDepth = fStringContinuationStyles[previousState], 0
            else:
                style, braceDepth = self._decodeFStringState(previousState)
            tokens = self._parseFString(line, 0, 0, style, braceDepth)
            if self._consumeTokens(tokens, tokensForLine):
                return tokensForLine
            if tokens:
                pos = tokens[-1].end

        elif previousState >= 1000:
            # Continuation of a (multiline) string nested inside a
            # replacement field of an f-string (see _decodeNestedStringState)
            fieldState, nestedState = self._decodeNestedStringState(previousState)
            style, braceDepth = self._decodeFStringState(fieldState)
            if nestedState <= 2:
                token = MultilineStringToken(line, 0, 0)
            else:
                token = StringToken(line, 0, 0)
            token._style = stringStylesByState[nestedState]
            tokens = self._findEndOfString(line, token)
            for token in tokens:
                tokensForLine.append(token)
                if isinstance(token, BlockState):
                    # The nested string continues on the next line; re-pack
                    # its state together with the f-string field state
                    tokensForLine[-1] = BlockState(
                        self._encodeNestedStringState(fieldState, token.state)
                    )
                    return tokensForLine
            # The nested string ended on this line: resume the f-string
            pos = token.end
            fTokens = self._parseFString(line, pos, pos, style, braceDepth)
            if self._consumeTokens(fTokens, tokensForLine):
                return tokensForLine
            if fTokens:
                pos = fTokens[-1].end

        # Enter the main loop that iterates over the tokens and skips strings
        while True:
            # Get next tokens
            tokens = self._findNextToken(line, pos)
            if not tokens:
                self._promoteMatchCaseSoftKeywords(tokensForLine)
                self._promoteLazySoftKeywords(tokensForLine)
                self._promotePrefixedCell(tokensForLine)
                return tokensForLine
            elif self._endsWithPlainString(tokens):
                # (F-string tokens are complete: _parseFString already found
                # the end of the f-string, or signalled its continuation)
                moreTokens = self._findEndOfString(line, tokens[-1])
                tokens = tokens[:-1] + moreTokens

            # Process tokens
            if self._consumeTokens(tokens, tokensForLine):
                return tokensForLine
            pos = tokens[-1].end

    @staticmethod
    def _promoteMatchCaseSoftKeywords(tokens):
        """promotes identifier tokens "match" and "case" to keyword tokens if appropriate

        list "tokens" contains the tokens of the current line

        A simple algorithm will be used that only knows about the tokens of the current
        line, but not about the lines before or after.
        If "match" or "case" is a keyword, its token in list "tokens" will be replaced by
        a keyword token.

        "match" or "case" will be considered a keyword if one of the two patterns is found:

        1.
            optional whitespace
            identifier token "match" or "case"
            all parenthesis like tokens ([{}]) must be properly closed
            colon (with optional whitespace)
            optional comment

        2.
            optional whitespace
            identifier token "match" or "case"
            parenthesis like tokens ([{}]) can be still open on the right side,
                assuming that they will be closed in the following lines
            optional comment


        single line examples where match or case is promoted to a keyword:
            match x:  # random comment
            match (x):
            match(
            case []:
            case {"x": x,
            case {"x": x,  # another comment
            case (0, 0):

        single line examples where match or case is NOT promoted to a keyword:
            match x
            case [(]:
            case {"x": x,}
            case {"x": x,)
            case (0, 0)

        False positives, i.e. promoting an identifier to a keyword erroneously, are very
        unlikely. One example is the line "match(" because it could be either followed by
        line "x)" and make it a normal function call, or it could be followed by line
        "x):" and make it a match statement.
        """

        indMatchCase = None
        closingParens = {"(": ")", "[": "]", "{": "}"}
        parensStack = []
        for i, token in enumerate(tokens):
            if i == 0 and isinstance(token, NonIdentifierToken):
                if str(token).isspace():
                    continue  # ignore whitespace before match or case identifiers
                else:
                    return
            elif indMatchCase is None:
                if isinstance(token, IdentifierToken) and str(token) in (
                    "match",
                    "case",
                ):
                    indMatchCase = i
                else:
                    return
            elif isinstance(token, OpenParenToken):
                parensStack.append(closingParens[str(token)])
            elif isinstance(token, CloseParenToken):
                if len(parensStack) > 0 and parensStack[-1] == str(token):
                    parensStack.pop()
                else:
                    return  # invalid parentheses (or square brackets or curly brackets)

        if indMatchCase is None:
            return
        i2 = -1  # index of the last token, not counting comment tokens
        if isinstance(tokens[i2], CommentToken):
            i2 = -2  # ignore the comment token at the end
            if len(tokens) < 3:
                return

        if len(parensStack) > 0:
            pass  # probably a match or case keyword, depending on the lines that follow
        elif (
            isinstance(tokens[i2], NonIdentifierToken)
            and str(tokens[i2]).strip() == ":"
        ):
            pass  # very likely a match or case keyword
        else:
            return  # not a match or case keyword

        t = tokens[indMatchCase]
        tokens[indMatchCase] = KeywordToken(t.line, t.start, t.end)

    @staticmethod
    def _promoteLazySoftKeywords(tokens):
        """promotes identifier token "lazy" to a keyword token if appropriate

        list "tokens" contains the tokens of the current line

        Soft keyword "lazy" was introduced in Python 3.15 via PEP 810.
        examples for lazy import syntaxes:
            lazy import json
            lazy from pathlib import Path

        If "lazy" is a keyword, its token in list "tokens" will be replaced by
        a keyword token.

        "lazy" will be considered a keyword if the tokens match the following pattern:
            optional whitespace
            identifier token "lazy"
            whitespace
            "import" or "from" keyword
            zero or more other tokens
        """

        if len(tokens) < 3:
            return

        tokensIter = iter(tokens)
        indLazyToken = 0
        token = next(tokensIter)
        if isinstance(token, NonIdentifierToken) and str(token).isspace():
            if len(tokens) < 4:
                return
            # ignore whitespace before the "lazy" token
            indLazyToken = 1
            token = next(tokensIter)
        if not isinstance(token, IdentifierToken) or str(token) != "lazy":
            return
        token = next(tokensIter)
        if not isinstance(token, NonIdentifierToken) or not str(token).isspace():
            return
        token = next(tokensIter)
        if not isinstance(token, KeywordToken) or str(token) not in ("import", "from"):
            return

        t = tokens[indLazyToken]
        tokens[indLazyToken] = KeywordToken(t.line, t.start, t.end)

    @staticmethod
    def _promotePrefixedCell(tokens):
        """promotes a comment token to a cellcomment token if appropriate

        list "tokens" contains the tokens of the current line

        A prefixed cell is a cell comment that starts with either
            "if 0:  ##"
            or
            "if 1:  ##"

        Extra whitespace is allowed before, after, and in between the parts.

        for example:
            if 0:  ## filter the signal
                ...

        When executing a cell, the if condition is ignored.
        """

        if len(tokens) < 5:
            return

        tokensIter = iter(tokens)
        token = next(tokensIter)
        if isinstance(token, NonIdentifierToken) and str(token).isspace():
            if len(tokens) < 6:
                return
            # ignore whitespace before the "if" token
            token = next(tokensIter)
        if not isinstance(token, KeywordToken) or str(token) != "if":
            return
        token = next(tokensIter)
        if not isinstance(token, NonIdentifierToken) or not str(token).isspace():
            return
        token = next(tokensIter)
        if not isinstance(token, NumberToken) or str(token) not in ("0", "1"):
            return
        token = next(tokensIter)
        if not isinstance(token, NonIdentifierToken) or not str(token).strip() == ":":
            return
        token = next(tokensIter)
        if not isinstance(token, CommentToken) or not str(token).startswith("##"):
            return

        assert token is tokens[-1]
        tokens[-1] = CellCommentToken(token.line, token.start, token.end)

    def _findEndOfString(self, line, token):
        """Find the end of a string. Returns a list with the given token
        (or a replacement, UnterminatedStringToken) and, if the string
        continues on the next line, a BlockState (in which case the line
        is finished).
        """

        # Set state
        self._identifierState(None)

        # Find the matching end in the rest of the line 
        # Do not use the start parameter of search, since ^ does not work then
        style = token._style
        endMatch = endProgs[style].search(line[token.end :])

        if endMatch:
            # The string does end on this line
            tokenArgs = line, token.start, token.end + endMatch.end()
            if style in tripleQuotes:
                token = MultilineStringToken(*tokenArgs)
            else:
                token.end = token.end + endMatch.end()
            return [token]
        else:
            # The string does not end on this line
            tokenArgs = line, token.start, token.end + len(line)
            if style in tripleQuotes:
                # A multiline string continues: state 1 (''') or 2 (""")
                return [
                    MultilineStringToken(*tokenArgs),
                    BlockState(multilineStringStates[style]),
                ]
            else:
                lineContMatch = stringLineContinuation.search(line[token.end :])
                if lineContMatch:
                    return [
                        StringToken(*tokenArgs),
                        BlockState(5 if style == "'" else 6),
                    ]
                return [UnterminatedStringToken(*tokenArgs)]

    @staticmethod
    def _encodeFStringState(style, braceDepth):
        """Encode an f-string's quote style and the brace depth of the
        enclosing replacement field into a single integer block state:

            state = 100 + fStringStyleCodes[style] * 100 + min(braceDepth, 99)

        The brace depth is capped at 99 (deeper nesting is a corner case
        that only affects the highlighting of continuation lines).

        Examples (state -> meaning):
            101 -> ' quote, depth 1    (line ends in f'{x)
            201 -> " quote, depth 1    (line ends in f"{x)
            301 -> ''' quote, depth 1  (line ends in f'''{x)
            401 -> \"\"\" quote, depth 1  (line ends in f\"\"\"{x)
            302 -> ''' quote, depth 2  (line ends in f'''{x:{y})
        """
        return 100 + fStringStyleCodes[style] * 100 + min(braceDepth, 99)

    @staticmethod
    def _decodeFStringState(state):
        """Decode a block state produced by _encodeFStringState into the
        f-string's quote style and replacement-field brace depth.

        Example: 402 -> ('\"\"\"', 2), i.e. a triple-double-quoted f-string
        with two enclosing replacement-field braces (the line ends in
        f\"\"\"{x:{y).
        """
        styleCode, braceDepth = divmod(state - 100, 100)
        return fStringCodeToStyle[styleCode], braceDepth

    @staticmethod
    def _encodeNestedStringState(fieldState, nestedState):
        """Encode the state of a (multiline) string nested inside an
        f-string replacement field, keeping the context of the enclosing
        field:

            state = 1000 + fieldState * 10 + nestedState

        fieldState is the 101-499 state of the enclosing field (see
        _encodeFStringState); nestedState is the nested string's own
        state (1, 2, 5 or 6: a string that continues on the next line).
        The 1000 offset and the *10 keep these combined states out of
        the plain field range (see the "Block states" documentation at
        the top of this module).

        Example: in f\"\"\"{ '''abc the field state is 401 (triple-double
        quote, depth 1) and the nested ''' string yields state 1, giving
        1000 + 401 * 10 + 1 = 5011. When the nested string continues,
        parseLine decodes this state, lets _findEndOfString produce the
        string's own continuation state, and re-encodes it here so that
        both contexts survive to the next line.
        """
        return 1000 + fieldState * 10 + nestedState

    @staticmethod
    def _decodeNestedStringState(state):
        """Decode a combined state produced by _encodeNestedStringState
        into a (fieldState, nestedState) tuple.

        Example: 5011 -> (401, 1), i.e. the enclosing field is a
        triple-double-quoted f-string at brace depth 1 and the nested
        string is a ''' multiline string.
        """
        nestedState = state % 10
        fieldState = (state - 1000 - nestedState) // 10
        return fieldState, nestedState

    def _parseFString(self, line, start, pos, style, braceDepth=0):
        """Parse an f-string (a formatted string literal).

        The literal (non-expression) parts of the f-string are tokenized
        as FStringToken (or as MultilineFStringToken for triple-quoted
        f-strings), the curly braces delimiting the replacement
        fields are tokenized as FStringOpenParenToken and
        FStringCloseParenToken, and the expressions inside the replacement
        fields are tokenized as normal Python code.

        The f-string is scanned in two modes: "literal" mode (text between
        replacement fields) and "field" mode (the expression inside {...},
        tokenized as normal Python code). When a line ends inside an
        f-string, a BlockState token signals the continuation and the
        next line resumes in the corresponding mode; see the "Block
        states" documentation at the top of this module for the encoding.

        line: the line that is being parsed
        start: the position of the start of the f-string (i.e. of the
            string prefix); for continuation lines this is 0
        pos: the position to continue parsing from (for a new f-string
            this is just after the opening quote, for continuation lines
            this is 0)
        style: the quote style of the f-string (a single or triple quote,
            single or double)
        braceDepth: the number of enclosing replacement-field curly
            braces; 0 means that we are in the literal part of the
            f-string (used when resuming a line inside an f-string)

        Returns a list of tokens; the last token can be a BlockState.
        """

        tokens = []
        literalStart = start  # Start of the current literal chunk
        mode = "field" if braceDepth > 0 else "literal"
        i = pos

        # Triple-quoted f-strings get their own token class (mirroring
        # MultilineStringToken for regular strings), so that they can be
        # styled separately from single-quoted f-strings
        stringTokenClass = (
            MultilineFStringToken if style in tripleQuotes else FStringToken
        )

        while True:
            if mode == "literal":
                # Scan the literal (non-expression) part of the f-string
                enteredField = False
                while i < len(line):
                    c = line[i]
                    if c == "\\":
                        if i + 1 >= len(line):
                            # A backslash at the end of the line: the
                            # f-string continues on the next line; the
                            # literal chunk (including the backslash) is
                            # emitted as-is
                            if len(line) > literalStart:
                                tokens.append(
                                    stringTokenClass(line, literalStart, len(line))
                                )
                            # States 7-10: the literal part continues on
                            # the next line (see "Block states" at the top
                            # of this module)
                            tokens.append(BlockState(fStringContinuationStates[style]))
                            return tokens
                        i += 2  # An escaped character (e.g. \" or \\)
                        continue
                    if line.startswith(style, i):
                        # The closing quote: the f-string ends here. The
                        # token always includes the quote itself, so it is
                        # emitted even when the literal chunk is otherwise
                        # empty (e.g. the quote right after a field)
                        tokens.append(
                            stringTokenClass(line, literalStart, i + len(style))
                        )
                        return tokens
                    if c == "{":
                        if line.startswith("{{", i):
                            i += 2  # An escaped curly brace: literal text
                            continue
                        # Start of a replacement field
                        if i > literalStart:
                            tokens.append(stringTokenClass(line, literalStart, i))
                        openBrace = FStringOpenParenToken(line, i, i + 1)
                        openBrace._style = "{"
                        tokens.append(openBrace)
                        mode = "field"
                        braceDepth = 1
                        i += 1
                        enteredField = True
                        break  # Switch to field mode
                    if c == "}":
                        if line.startswith("}}", i):
                            i += 2  # An escaped curly brace: literal text
                            continue
                        # A single closing brace in the literal part is
                        # invalid Python; be lenient and treat it as text
                        i += 1
                        continue
                    i += 1

                if i >= len(line) and not enteredField:
                    # End of the line in the literal part
                    if style in tripleQuotes:
                        # A triple-quoted f-string continues on the next
                        # line (states 7/8)
                        if i > literalStart:
                            tokens.append(stringTokenClass(line, literalStart, i))
                        tokens.append(BlockState(fStringContinuationStates[style]))
                    else:
                        # A single-quoted f-string does not end here
                        if i > literalStart:
                            tokens.append(
                                UnterminatedFStringToken(line, literalStart, i)
                            )
                    return tokens

            # Mode is "field" here: tokenize the expression inside the
            # replacement field as normal Python code
            eolInField = True
            while i < len(line):
                chunk = self._findNextToken(line, i)
                if not chunk:
                    break
                if self._endsWithPlainString(chunk):
                    # A (possibly multiline) string inside the expression
                    chunk = chunk[:-1] + self._findEndOfString(line, chunk[-1])

                fieldEnded = False
                for t in chunk:
                    if isinstance(t, BlockState):
                        if t.state in (1, 2, 5, 6):
                            # A (multiline) string inside the expression
                            # continues on the next line; pack its state
                            # together with the f-string field state
                            # (a combined state >= 1000, see
                            # _encodeNestedStringState) so that the
                            # replacement field can be resumed after
                            # the string ends
                            tokens.append(
                                BlockState(
                                    self._encodeNestedStringState(
                                        self._encodeFStringState(style, braceDepth),
                                        t.state,
                                    )
                                )
                            )
                        elif t.state in (0, 3, 4) and stringLineContinuation.search(
                            line
                        ):
                            # A backslash line continuation inside the
                            # expression: the field continues on the next
                            # line (states 101-499)
                            tokens.append(
                                BlockState(self._encodeFStringState(style, braceDepth))
                            )
                        else:
                            tokens.append(t)
                        return tokens
                    if type(t) is OpenParenToken and t._style == "{":
                        # A curly brace inside a replacement field
                        openBrace = FStringOpenParenToken(t.line, t.start, t.end)
                        openBrace._style = "{"
                        tokens.append(openBrace)
                        braceDepth += 1
                    elif type(t) is CloseParenToken and t._style == "}":
                        closeBrace = FStringCloseParenToken(t.line, t.start, t.end)
                        closeBrace._style = "}"
                        tokens.append(closeBrace)
                        braceDepth -= 1
                        if braceDepth <= 0:
                            # The replacement field ends here; back to the
                            # literal part of the f-string
                            mode = "literal"
                            literalStart = t.end
                            i = t.end
                            fieldEnded = True
                            break
                    else:
                        tokens.append(t)

                if fieldEnded:
                    # Back to the literal part: break out of the field loop;
                    # the outer loop will continue in literal mode
                    eolInField = False
                    break
                i = chunk[-1].end

            if eolInField:
                # End of the line inside a replacement field: the field can
                # continue on the next line (states 101-499; multiline
                # expressions are allowed as of PEP 701, Python 3.12)
                tokens.append(BlockState(self._encodeFStringState(style, braceDepth)))
                return tokens

    def _findNextToken(self, line, pos):
        """Returns a token or None if no new tokens can be found."""

        # Init tokens, if pos too large, we are done
        if pos > len(line):
            return None
        tokens = []

        # Find the start of the next string or comment
        match = tokenProg.search(line, pos)

        # Process the Non-Identifier between pos and match.start() or
        # end of line
        nonIdentifierEnd = match.start() if match else len(line)

        # Return the Non-Identifier token if non-null
        # todo: here it goes wrong (allow returning more than one token?)
        token = NonIdentifierToken(line, pos, nonIdentifierEnd)
        strippedNonIdentifier = str(token).strip()
        if token:
            tokens.append(token)

        # Do checks for line continuation and identifierState Is the
        # last non-whitespace a line-continuation character?
        lineContinuation = strippedNonIdentifier.endswith("\\")

        # Cancel the identifierState if there are non-whitespace
        # characters after def or class; but not for an empty remainder
        # and not for a lone backslash (which continues a def/class
        # line)
        if strippedNonIdentifier not in ("", "\\"):
            self._identifierState(None)

        # If no match, we are done processing the line
        if not match:
            if lineContinuation:
                tokens.append(BlockState(self._identifierState()))
            return tokens

        # The rest is to establish what identifier we are dealing with

        # Parse comment
        if match.group() == "#":
            matchStart = match.start()
            if not line[:matchStart].strip() and (
                line[matchStart:].startswith(("##", "#%%", "# %%"))
            ):
                tokens.append(CellCommentToken(line, matchStart, len(line)))
            elif self._isTodoItem(line[matchStart + 1 :]):
                tokens.append(TodoCommentToken(line, matchStart, len(line)))
            else:
                tokens.append(CommentToken(line, matchStart, len(line)))
            if lineContinuation:
                tokens.append(BlockState(self._identifierState()))
            return tokens

        # If there are non-whitespace characters after def or class,
        # cancel the identifierState (this time, also if there is just a \
        # since apparently it was not on the end of a line)
        if strippedNonIdentifier != "":
            self._identifierState(None)

        # Identifier ("a word or number") Find out whether it is a key word
        if match.group(4) is not None:
            identifier = match.group(4)
            tokenArgs = line, match.start(), match.end()

            # Set identifier state
            identifierState = self._identifierState(identifier)

            if identifier in self._keywords:
                tokens.append(KeywordToken(*tokenArgs))
            elif identifier in self._builtins and (
                "." + identifier not in line and "def " + identifier not in line
            ):
                tokens.append(BuiltinsToken(*tokenArgs))
            elif identifier in self._instance:
                tokens.append(InstanceToken(*tokenArgs))
            elif identifier[0] in "0123456789":
                self._identifierState(None)
                tokens.append(NumberToken(*tokenArgs))
            else:
                if identifierState == 3 and line[match.end() :].lstrip().startswith(
                    "("
                ):
                    tokens.append(FunctionNameToken(*tokenArgs))
                elif identifierState == 4:
                    tokens.append(ClassNameToken(*tokenArgs))
                else:
                    tokens.append(IdentifierToken(*tokenArgs))

        elif match.group(3) is not None:
            # We have matched a string-start
            # Find the string style ( ' or " or ''' or """)
            prefix = match.group(2) or ""
            if ("f" in prefix.lower()) or ("t" in prefix.lower()):
                # An f-string or a template string: tokenize it with
                # the f-string state machine (this also covers raw
                # f-strings, e.g. rf'...')
                return tokens + self._parseFString(
                    line, match.start(), match.end(), match.group(3)
                )
            token = StringToken(line, match.start(), match.end())
            token._style = match.group(3)  # The style is in match group 3
            tokens.append(token)
        elif match.group(5) is not None:
            token = OpenParenToken(line, match.start(), match.end())
            token._style = match.group(5)
            tokens.append(token)
        elif match.group(6) is not None:
            token = CloseParenToken(line, match.start(), match.end())
            token._style = match.group(6)
            tokens.append(token)
        elif match.group(7) is not None:
            token = IllegalToken(line, match.start(), match.end())
            token._style = match.group(7)
            tokens.append(token)

        # Done
        return tokens


class PythonParser(PythonParser):  # Ambiguous Python parser
    """Parser for either Python2 or Python3, and we do not know which."""

    _extensions = [".py", ".pyw", ".FCMacro"]
    _shebangKeywords = ["python"]
    # The list of keywords is overridden by the Python2/3 specific parsers
    _keywords = pythonKeywords
    # The list of builtins and instances is overridden by the Python2/3 specific parsers
    _builtins = pythonBuiltins
    _instance = pythonInstance

    @classmethod
    def disambiguate(cls, text):
        # try to look into the source...
        # or ... well, ppl should use Python3. Use a shebang to annotate a Python file as Python 2
        return "python3"


class Python2Parser(PythonParser):
    """Parser for Python 2.x code."""

    # The application should choose whether to set the Py 2 specific parser
    _extensions = []
    _shebangKeywords = ["python2"]
    _keywords = python2Keywords
    _builtins = python2Builtins
    _instance = python2Instance


class Python3Parser(PythonParser):
    """Parser for Python 3.x code."""

    # The application should choose whether to set the Py 3 specific parser
    _extensions = []
    _shebangKeywords = ["python3"]
    _keywords = python3Keywords
    _builtins = python3Builtins
    _instance = python3Instance
