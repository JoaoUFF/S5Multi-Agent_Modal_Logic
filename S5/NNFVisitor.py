import S5.AST_S5 as ast
import S5.form_visitor as visitor

def modal_double_negation(subform):
    while isinstance(subform,ast.Not):
        subsubform = subform.operand
        if isinstance(subsubform,ast.Not):
            subform = subsubform.operand
        elif isinstance(subsubform,ast.Know):
            subform = ast.Believe(subsubform.agent,ast.Not(subsubform.operand))
        elif isinstance(subsubform,ast.Believe):
            subform = ast.Know(subsubform.agent,ast.Not(subsubform.operand))
        else:
            break
    return subform

class ToNNF(visitor.FormulaVisitor) :
    
    def __init__(self) :
        self.result = {} # a dictionary to avoid computing twice the same subformula

    def visit_var(self, var, curr_world, agent) :
        return var
    
    def visit_true(self ,cons, curr_world, agent) :
        return cons
    
    def visit_false(self ,cons, curr_world, agent) :
        return cons
    
    def visit_not(self, not_exp, curr_world, agent) :
        if str(not_exp) in self.result :
            return self.result[str(not_exp)] 
        else :
            subform = not_exp.operand
            if (isinstance(subform, ast.Var)) : # var case
                self.result[str(not_exp)] = not_exp
            elif (isinstance(subform, ast.Top)) :
                self.result[str(not_exp)] = ast.Bot()
            elif (isinstance(subform, ast.Bot)) :
                self.result[str(not_exp)] = ast.Top()
            elif (isinstance(subform, ast.Not)) : # not case
                self.result[str(not_exp)] = subform.operand.accept(self)
            elif (isinstance(subform, ast.And)) : # and case
                self.result[str(not_exp)] = ast.Or(ast.Not(subform.left).accept(self), ast.Not(subform.right).accept(self))
            elif (isinstance(subform, ast.Or)) :   # or case
                self.result[str(not_exp)] = ast.And(ast.Not(subform.left).accept(self), ast.Not(subform.right).accept(self))
            elif (isinstance(subform, ast.Box)) :   # box case  
                self.result[str(not_exp)] = ast.Diamond(ast.Not(subform.operand).accept(self))
                
            elif (isinstance(subform, ast.Diamond)) :  #  diamond case
                self.result[str(not_exp)] = ast.Box(ast.Not(subform.operand).accept(self))
                
            elif (isinstance(subform, ast.Know)) :  # know case
                self.result[str(not_exp)] = ast.Believe(subform.agent,ast.Not(subform.operand).accept(self))
            elif (isinstance(subform, ast.Believe)) :  # believe case
                self.result[str(not_exp)] = ast.Know(subform.agent,ast.Not(subform.operand).accept(self))

            elif(isinstance(subform, ast.Implication)) :  # implication case
                self.result[str(not_exp)] = ast.And(subform.left.accept(self), ast.Not(subform.right).accept(self))

            return self.result[str(not_exp)]
        
    def visit_and(self, and_exp, curr_world, agent) :
        if str(and_exp) in self.result :
            return self.result[str(and_exp)]
        else :
            self.result[str(and_exp)] = ast.And(and_exp.left.accept(self), and_exp.right.accept(self))
            return self.result[str(and_exp)]
    
    def visit_or(self, or_exp, curr_world, agent) :
        if str(or_exp) in self.result :
            return self.result[str(or_exp)]
        else :
            self.result[str(or_exp)] = ast.Or(or_exp.left.accept(self), or_exp.right.accept(self))
            return self.result[str(or_exp)]

    def visit_implication(self, imp_exp, curr_world, agent) :
        if str(imp_exp) in self.result :
            return self.result[str(imp_exp)]
        else :
            self.result[str(imp_exp)] = ast.Or(ast.Not(imp_exp.left).accept(self), imp_exp.right.accept(self))
            return self.result[str(imp_exp)]

    def visit_box(self, box_exp, curr_world, agent) :
        if str(box_exp) in self.result :
            return self.result[str(box_exp)]
        else :
            self.result[str(box_exp)] = ast.Box(box_exp.operand.accept(self))
        return self.result[str(box_exp)]
    
    def visit_diamond(self, diamond_exp, curr_world, agent) :
        if str(diamond_exp) in self.result :
            return self.result[str(diamond_exp)]
        else :
            self.result[str(diamond_exp)] = ast.Diamond(diamond_exp.operand.accept(self))
            return self.result[str(diamond_exp)]
    
    def visit_know(self, know_exp, curr_world, agent) :
        if str(know_exp) in self.result :
            return self.result[str(know_exp)]
        else :
            subform = know_exp.operand
            subform = modal_double_negation(subform)
            if isinstance(subform,ast.Know) and subform.agent == know_exp.agent:
                self.result[str(know_exp)] = ast.Know(know_exp.agent, subform.operand.accept(self))

            elif isinstance(subform,ast.Believe) and subform.agent == know_exp.agent:
                self.result[str(know_exp)] = ast.Believe(know_exp.agent, subform.operand.accept(self))
            else:                
                self.result[str(know_exp)] = ast.Know(know_exp.agent, know_exp.operand.accept(self))
            return self.result[str(know_exp)]
    
    def visit_believe(self, believe_exp, curr_world, agent) :
        if str(believe_exp) in self.result :
            return self.result[str(believe_exp)]
        else :
            subform = believe_exp.operand
            subform = modal_double_negation(subform)
            if isinstance(subform,ast.Know) and subform.agent == believe_exp.agent:
                self.result[str(believe_exp)] = ast.Know(believe_exp.agent, subform.operand.accept(self))
            elif isinstance(subform,ast.Believe) and subform.agent == believe_exp.agent:
                self.result[str(believe_exp)] = ast.Believe(believe_exp.agent, subform.operand.accept(self))
            else:
                self.result[str(believe_exp)] = ast.Believe(believe_exp.agent, believe_exp.operand.accept(self))
            return self.result[str(believe_exp)]