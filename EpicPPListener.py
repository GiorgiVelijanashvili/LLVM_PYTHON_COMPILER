# Generated from EpicPP.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .EpicPPParser import EpicPPParser
else:
    from EpicPPParser import EpicPPParser

# This class defines a complete listener for a parse tree produced by EpicPPParser.
class EpicPPListener(ParseTreeListener):

    # Enter a parse tree produced by EpicPPParser#program.
    def enterProgram(self, ctx:EpicPPParser.ProgramContext):
        pass

    # Exit a parse tree produced by EpicPPParser#program.
    def exitProgram(self, ctx:EpicPPParser.ProgramContext):
        pass


    # Enter a parse tree produced by EpicPPParser#decl.
    def enterDecl(self, ctx:EpicPPParser.DeclContext):
        pass

    # Exit a parse tree produced by EpicPPParser#decl.
    def exitDecl(self, ctx:EpicPPParser.DeclContext):
        pass


    # Enter a parse tree produced by EpicPPParser#func.
    def enterFunc(self, ctx:EpicPPParser.FuncContext):
        pass

    # Exit a parse tree produced by EpicPPParser#func.
    def exitFunc(self, ctx:EpicPPParser.FuncContext):
        pass


    # Enter a parse tree produced by EpicPPParser#struct.
    def enterStruct(self, ctx:EpicPPParser.StructContext):
        pass

    # Exit a parse tree produced by EpicPPParser#struct.
    def exitStruct(self, ctx:EpicPPParser.StructContext):
        pass


    # Enter a parse tree produced by EpicPPParser#typedVar.
    def enterTypedVar(self, ctx:EpicPPParser.TypedVarContext):
        pass

    # Exit a parse tree produced by EpicPPParser#typedVar.
    def exitTypedVar(self, ctx:EpicPPParser.TypedVarContext):
        pass


    # Enter a parse tree produced by EpicPPParser#SimpleStmt.
    def enterSimpleStmt(self, ctx:EpicPPParser.SimpleStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#SimpleStmt.
    def exitSimpleStmt(self, ctx:EpicPPParser.SimpleStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#BlockStmt.
    def enterBlockStmt(self, ctx:EpicPPParser.BlockStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#BlockStmt.
    def exitBlockStmt(self, ctx:EpicPPParser.BlockStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#ForStmt.
    def enterForStmt(self, ctx:EpicPPParser.ForStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#ForStmt.
    def exitForStmt(self, ctx:EpicPPParser.ForStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#WhileStmt.
    def enterWhileStmt(self, ctx:EpicPPParser.WhileStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#WhileStmt.
    def exitWhileStmt(self, ctx:EpicPPParser.WhileStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#IfStmt.
    def enterIfStmt(self, ctx:EpicPPParser.IfStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#IfStmt.
    def exitIfStmt(self, ctx:EpicPPParser.IfStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#EmptyStmt.
    def enterEmptyStmt(self, ctx:EpicPPParser.EmptyStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#EmptyStmt.
    def exitEmptyStmt(self, ctx:EpicPPParser.EmptyStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#ExprStmt.
    def enterExprStmt(self, ctx:EpicPPParser.ExprStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#ExprStmt.
    def exitExprStmt(self, ctx:EpicPPParser.ExprStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#DeclStmt.
    def enterDeclStmt(self, ctx:EpicPPParser.DeclStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#DeclStmt.
    def exitDeclStmt(self, ctx:EpicPPParser.DeclStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#AssignStmt.
    def enterAssignStmt(self, ctx:EpicPPParser.AssignStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#AssignStmt.
    def exitAssignStmt(self, ctx:EpicPPParser.AssignStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#BreakStmt.
    def enterBreakStmt(self, ctx:EpicPPParser.BreakStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#BreakStmt.
    def exitBreakStmt(self, ctx:EpicPPParser.BreakStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#ContinueStmt.
    def enterContinueStmt(self, ctx:EpicPPParser.ContinueStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#ContinueStmt.
    def exitContinueStmt(self, ctx:EpicPPParser.ContinueStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#ReturnStmt.
    def enterReturnStmt(self, ctx:EpicPPParser.ReturnStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#ReturnStmt.
    def exitReturnStmt(self, ctx:EpicPPParser.ReturnStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#DeleteStmt.
    def enterDeleteStmt(self, ctx:EpicPPParser.DeleteStmtContext):
        pass

    # Exit a parse tree produced by EpicPPParser#DeleteStmt.
    def exitDeleteStmt(self, ctx:EpicPPParser.DeleteStmtContext):
        pass


    # Enter a parse tree produced by EpicPPParser#NewArrayExpr.
    def enterNewArrayExpr(self, ctx:EpicPPParser.NewArrayExprContext):
        pass

    # Exit a parse tree produced by EpicPPParser#NewArrayExpr.
    def exitNewArrayExpr(self, ctx:EpicPPParser.NewArrayExprContext):
        pass


    # Enter a parse tree produced by EpicPPParser#NewExpr.
    def enterNewExpr(self, ctx:EpicPPParser.NewExprContext):
        pass

    # Exit a parse tree produced by EpicPPParser#NewExpr.
    def exitNewExpr(self, ctx:EpicPPParser.NewExprContext):
        pass


    # Enter a parse tree produced by EpicPPParser#LiteralExpr.
    def enterLiteralExpr(self, ctx:EpicPPParser.LiteralExprContext):
        pass

    # Exit a parse tree produced by EpicPPParser#LiteralExpr.
    def exitLiteralExpr(self, ctx:EpicPPParser.LiteralExprContext):
        pass


    # Enter a parse tree produced by EpicPPParser#VarExpr.
    def enterVarExpr(self, ctx:EpicPPParser.VarExprContext):
        pass

    # Exit a parse tree produced by EpicPPParser#VarExpr.
    def exitVarExpr(self, ctx:EpicPPParser.VarExprContext):
        pass


    # Enter a parse tree produced by EpicPPParser#CallExpr.
    def enterCallExpr(self, ctx:EpicPPParser.CallExprContext):
        pass

    # Exit a parse tree produced by EpicPPParser#CallExpr.
    def exitCallExpr(self, ctx:EpicPPParser.CallExprContext):
        pass


    # Enter a parse tree produced by EpicPPParser#BinExpr.
    def enterBinExpr(self, ctx:EpicPPParser.BinExprContext):
        pass

    # Exit a parse tree produced by EpicPPParser#BinExpr.
    def exitBinExpr(self, ctx:EpicPPParser.BinExprContext):
        pass


    # Enter a parse tree produced by EpicPPParser#DotExpr.
    def enterDotExpr(self, ctx:EpicPPParser.DotExprContext):
        pass

    # Exit a parse tree produced by EpicPPParser#DotExpr.
    def exitDotExpr(self, ctx:EpicPPParser.DotExprContext):
        pass


    # Enter a parse tree produced by EpicPPParser#ParenExpr.
    def enterParenExpr(self, ctx:EpicPPParser.ParenExprContext):
        pass

    # Exit a parse tree produced by EpicPPParser#ParenExpr.
    def exitParenExpr(self, ctx:EpicPPParser.ParenExprContext):
        pass


    # Enter a parse tree produced by EpicPPParser#UnaryExpr.
    def enterUnaryExpr(self, ctx:EpicPPParser.UnaryExprContext):
        pass

    # Exit a parse tree produced by EpicPPParser#UnaryExpr.
    def exitUnaryExpr(self, ctx:EpicPPParser.UnaryExprContext):
        pass


    # Enter a parse tree produced by EpicPPParser#IndexExpr.
    def enterIndexExpr(self, ctx:EpicPPParser.IndexExprContext):
        pass

    # Exit a parse tree produced by EpicPPParser#IndexExpr.
    def exitIndexExpr(self, ctx:EpicPPParser.IndexExprContext):
        pass


    # Enter a parse tree produced by EpicPPParser#ConvExpr.
    def enterConvExpr(self, ctx:EpicPPParser.ConvExprContext):
        pass

    # Exit a parse tree produced by EpicPPParser#ConvExpr.
    def exitConvExpr(self, ctx:EpicPPParser.ConvExprContext):
        pass


    # Enter a parse tree produced by EpicPPParser#Dec.
    def enterDec(self, ctx:EpicPPParser.DecContext):
        pass

    # Exit a parse tree produced by EpicPPParser#Dec.
    def exitDec(self, ctx:EpicPPParser.DecContext):
        pass


    # Enter a parse tree produced by EpicPPParser#Hex.
    def enterHex(self, ctx:EpicPPParser.HexContext):
        pass

    # Exit a parse tree produced by EpicPPParser#Hex.
    def exitHex(self, ctx:EpicPPParser.HexContext):
        pass


    # Enter a parse tree produced by EpicPPParser#Float.
    def enterFloat(self, ctx:EpicPPParser.FloatContext):
        pass

    # Exit a parse tree produced by EpicPPParser#Float.
    def exitFloat(self, ctx:EpicPPParser.FloatContext):
        pass


    # Enter a parse tree produced by EpicPPParser#Char.
    def enterChar(self, ctx:EpicPPParser.CharContext):
        pass

    # Exit a parse tree produced by EpicPPParser#Char.
    def exitChar(self, ctx:EpicPPParser.CharContext):
        pass


    # Enter a parse tree produced by EpicPPParser#String.
    def enterString(self, ctx:EpicPPParser.StringContext):
        pass

    # Exit a parse tree produced by EpicPPParser#String.
    def exitString(self, ctx:EpicPPParser.StringContext):
        pass


    # Enter a parse tree produced by EpicPPParser#Bool.
    def enterBool(self, ctx:EpicPPParser.BoolContext):
        pass

    # Exit a parse tree produced by EpicPPParser#Bool.
    def exitBool(self, ctx:EpicPPParser.BoolContext):
        pass


    # Enter a parse tree produced by EpicPPParser#Null.
    def enterNull(self, ctx:EpicPPParser.NullContext):
        pass

    # Exit a parse tree produced by EpicPPParser#Null.
    def exitNull(self, ctx:EpicPPParser.NullContext):
        pass


    # Enter a parse tree produced by EpicPPParser#None.
    def enterNone(self, ctx:EpicPPParser.NoneContext):
        pass

    # Exit a parse tree produced by EpicPPParser#None.
    def exitNone(self, ctx:EpicPPParser.NoneContext):
        pass


    # Enter a parse tree produced by EpicPPParser#BuiltinType.
    def enterBuiltinType(self, ctx:EpicPPParser.BuiltinTypeContext):
        pass

    # Exit a parse tree produced by EpicPPParser#BuiltinType.
    def exitBuiltinType(self, ctx:EpicPPParser.BuiltinTypeContext):
        pass


    # Enter a parse tree produced by EpicPPParser#UserType.
    def enterUserType(self, ctx:EpicPPParser.UserTypeContext):
        pass

    # Exit a parse tree produced by EpicPPParser#UserType.
    def exitUserType(self, ctx:EpicPPParser.UserTypeContext):
        pass


    # Enter a parse tree produced by EpicPPParser#PtrType.
    def enterPtrType(self, ctx:EpicPPParser.PtrTypeContext):
        pass

    # Exit a parse tree produced by EpicPPParser#PtrType.
    def exitPtrType(self, ctx:EpicPPParser.PtrTypeContext):
        pass



del EpicPPParser