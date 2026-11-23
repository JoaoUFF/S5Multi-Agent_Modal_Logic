import logging
import S5.AST_S5 as ast
from lark import Lark, Transformer, v_args
logging.basicConfig(level=logging.DEBUG)

# Define the grammar for plain fuzzy formulas
grammar = """
    ?start: form
    ?form: imp
    ?imp: conj
          | imp "->" conj -> implication
    ?conj: disj
         | conj "&" disj -> boolean_and
    
    ?disj: elem
         | disj "|" elem-> boolean_or
     
    ?elem: "~" elem -> boolean_not
         | "E" elem -> diamond
         | "A" elem -> box
         | "K" agent elem -> know
         | "B" agent elem -> believe
         | var
         | "true" -> true
         | "false" -> false
         | "(" form ")"

    var: /[a-z_][a-z0-9_]*/   // Variable: alphanumeric starting with a letter
    agent: /[0-9][0-9]*/ // Agent: numeric starting with a digit
    %import common.CNAME
    %import common.WS
    %ignore WS
"""

@v_args(inline=True)

# we define a transformer for creating the AST
class ASTTransformer(Transformer) :
    implication = ast.Implication
    boolean_and = ast.And
    boolean_or = ast.Or
    boolean_not = ast.Not
    box = ast.Box
    diamond = ast.Diamond
    know = ast.Know
    believe = ast.Believe
    agent = ast.Agent
    var = ast.Var
    true = ast.Top
    false = ast.Bot

# a function to parse a string, it returns an AST
def parse(form) :
    parser = Lark(grammar, start='start', parser='lalr',  debug=True)
    tree = parser.parse(form)
    return ASTTransformer().transform(tree)