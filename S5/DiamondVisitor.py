import ast
import S5.form_visitor  as visitor
from S5.graph import S5_States


class DiamondVisitor(visitor.FormulaVisitor) :
    
    def __init__(self) :
        self.graph = S5_States()
        pass

    def visit_true(self ,cons, info, agent) :
        return 0
    
    def visit_false(self ,cons, info, agent) :
        return 0

    def visit_var(self, var, info, agent) :
        return 0

    def visit_not(self, not_form, info, agent) :
        return not_form.operand.accept(self)
    
    def visit_or(self, or_exp, info, agent) :
        left = or_exp.left.accept(self)
        right = or_exp.right.accept(self)
        return max(left, right)
    
    def visit_and(self, and_exp, info, agent) :
        left = and_exp.left.accept(self)
        right = and_exp.right.accept(self)
        return left+right

    def visit_diamond(self, diamond, info, agent) :
        self.graph.create_node()
        return diamond.operand.accept(self)+1

    def visit_box(self, box, info, agent) :
        return box.operand.accept(self)
    
    def visit_know(self, know, info, agent) :
        return know.operand.accept(self)

    def visit_believe(self, believe, info, agent) :
        believe.agent.visible_worlds.append(self.graph.n)
        self.graph.create_node()
        return believe.operand.accept(self)+1

    def render_graph(self, filename):
        self.graph.generate_graph(filename)