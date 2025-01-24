# Generated from EpicPP.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .EpicPPParser import EpicPPParser
else:
    from EpicPPParser import EpicPPParser

# This class defines a complete generic visitor for a parse tree produced by EpicPPParser.

class EpicPPVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by EpicPPParser#program.
    def visitProgram(self, ctx:EpicPPParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#decl.
    def visitDecl(self, ctx:EpicPPParser.DeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#func.
    def visitFunc(self, ctx:EpicPPParser.FuncContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#struct.
    def visitStruct(self, ctx:EpicPPParser.StructContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#typedVar.
    def visitTypedVar(self, ctx:EpicPPParser.TypedVarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#SimpleStmt.
    def visitSimpleStmt(self, ctx:EpicPPParser.SimpleStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#BlockStmt.
    def visitBlockStmt(self, ctx:EpicPPParser.BlockStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#ForStmt.
    def visitForStmt(self, ctx:EpicPPParser.ForStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#WhileStmt.
    def visitWhileStmt(self, ctx:EpicPPParser.WhileStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#IfStmt.
    def visitIfStmt(self, ctx:EpicPPParser.IfStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#EmptyStmt.
    def visitEmptyStmt(self, ctx:EpicPPParser.EmptyStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#ExprStmt.
    def visitExprStmt(self, ctx:EpicPPParser.ExprStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#DeclStmt.
    def visitDeclStmt(self, ctx:EpicPPParser.DeclStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#AssignStmt.
    def visitAssignStmt(self, ctx:EpicPPParser.AssignStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#BreakStmt.
    def visitBreakStmt(self, ctx:EpicPPParser.BreakStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#ContinueStmt.
    def visitContinueStmt(self, ctx:EpicPPParser.ContinueStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#ReturnStmt.
    def visitReturnStmt(self, ctx:EpicPPParser.ReturnStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#DeleteStmt.
    def visitDeleteStmt(self, ctx:EpicPPParser.DeleteStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#NewArrayExpr.
    def visitNewArrayExpr(self, ctx:EpicPPParser.NewArrayExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#NewExpr.
    def visitNewExpr(self, ctx:EpicPPParser.NewExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#LiteralExpr.
    def visitLiteralExpr(self, ctx:EpicPPParser.LiteralExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#VarExpr.
    def visitVarExpr(self, ctx:EpicPPParser.VarExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#CallExpr.
    def visitCallExpr(self, ctx:EpicPPParser.CallExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#BinExpr.
    def visitBinExpr(self, ctx:EpicPPParser.BinExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#DotExpr.
    def visitDotExpr(self, ctx:EpicPPParser.DotExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#ParenExpr.
    def visitParenExpr(self, ctx:EpicPPParser.ParenExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#UnaryExpr.
    def visitUnaryExpr(self, ctx:EpicPPParser.UnaryExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#IndexExpr.
    def visitIndexExpr(self, ctx:EpicPPParser.IndexExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#ConvExpr.
    def visitConvExpr(self, ctx:EpicPPParser.ConvExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#Dec.
    def visitDec(self, ctx:EpicPPParser.DecContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#Hex.
    def visitHex(self, ctx:EpicPPParser.HexContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#Float.
    def visitFloat(self, ctx:EpicPPParser.FloatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#Char.
    def visitChar(self, ctx:EpicPPParser.CharContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#String.
    def visitString(self, ctx:EpicPPParser.StringContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#Bool.
    def visitBool(self, ctx:EpicPPParser.BoolContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#Null.
    def visitNull(self, ctx:EpicPPParser.NullContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#None.
    def visitNone(self, ctx:EpicPPParser.NoneContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#BuiltinType.
    def visitBuiltinType(self, ctx:EpicPPParser.BuiltinTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#UserType.
    def visitUserType(self, ctx:EpicPPParser.UserTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EpicPPParser#PtrType.
    def visitPtrType(self, ctx:EpicPPParser.PtrTypeContext):
        return self.visitChildren(ctx)



del EpicPPParser