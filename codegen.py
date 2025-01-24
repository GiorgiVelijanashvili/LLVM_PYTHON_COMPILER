import sys
from antlr4 import FileStream, CommonTokenStream
from antlr4.error.ErrorListener import ErrorListener, ConsoleErrorListener
from EpicPPLexer import EpicPPLexer
from EpicPPParser import EpicPPParser
from EpicPPVisitor import EpicPPVisitor
from llvmlite import ir


class ErrorHandler(ErrorListener):
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        _ = recognizer
        _ = offendingSymbol
        _ = e
        print(f'syntax error: {line}:{column}: {msg}')
        sys.exit(1)


class IRBuilder(EpicPPVisitor):
    def __inject_system_funcs(self):
        '''inject pre-defined system functions that you will need for your implementation'''

        self.__calloc_func = ir.Function(self.module, ir.FunctionType(
            args=[ir.IntType(64), ir.IntType(64)],
            return_type=ir.PointerType(ir.IntType(8)),
        ), name='$sys_calloc')

        self.__free_func = ir.Function(self.module, ir.FunctionType(
            args=[ir.PointerType(ir.IntType(8))],
            return_type=ir.VoidType(),
        ), name='$sys_free')

        self.__write_i64_func = ir.Function(self.module, ir.FunctionType(
            args=[ir.IntType(64)],
            return_type=ir.VoidType(),
        ), name='$sys_write_i64')

        self.__write_f64_func = ir.Function(self.module, ir.FunctionType(
            args=[ir.DoubleType()],
            return_type=ir.VoidType(),
        ), name='$sys_write_f64')

        self.__write_bool_func = ir.Function(self.module, ir.FunctionType(
            args=[ir.IntType(1)],
            return_type=ir.VoidType(),
        ), name='$sys_write_bool')

        self.__write_char_func = ir.Function(self.module, ir.FunctionType(
            args=[ir.IntType(8)],
            return_type=ir.VoidType(),
        ), name='$sys_write_char')

        self.__write_str_func = ir.Function(self.module, ir.FunctionType(
            args=[ir.PointerType(ir.IntType(8))],
            return_type=ir.VoidType(),
        ), name='$sys_write_str')

    def __init__(self):
        self.module = ir.Module(name='main')
        self.__inject_system_funcs()
        # TODO: write some code.

    


def codegen(filename: str) -> ir.Module:
    # create input stream
    in_stream = FileStream(filename)

    # create a lexer
    lexer = EpicPPLexer(in_stream)
    lexer.addErrorListener(ErrorHandler())
    lexer.removeErrorListener(ConsoleErrorListener.INSTANCE)

    # create a parser with the lexer as an input
    stream = CommonTokenStream(lexer)
    parser = EpicPPParser(stream)
    parser.addErrorListener(ErrorHandler())
    parser.removeErrorListener(ConsoleErrorListener.INSTANCE)

    # use the parser to obtain an abstract syntax tree
    tree = parser.program()

    # create a builder
    builder = IRBuilder()

    # traverse the tree and build the IR
    # TODO: write some code.

    return builder.module
