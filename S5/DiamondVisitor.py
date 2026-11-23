import ast
import S5.form_visitor  as visitor
from S5.graph import S5_States


class DiamondVisitor(visitor.FormulaVisitor) :
    
    def __init__(self) :
        self.graph = S5_States()

    def visit_true(self ,cons, curr_world, agent) :
        return 0
    
    def visit_false(self ,cons, curr_world, agent) :
        return 0

    def visit_var(self, var, curr_world, agent) :
        return 0

    def visit_not(self, not_form, curr_world, agent) :
        return not_form.operand.accept(self)
    
    def visit_or(self, or_exp, curr_world, agent) :
        left = or_exp.left.accept(self)
        right = or_exp.right.accept(self)
        return max(left, right)
    
    def visit_and(self, and_exp, curr_world, agent) :
        left = and_exp.left.accept(self)
        right = and_exp.right.accept(self)
        return left+right

    def visit_diamond(self, diamond, curr_world, agent) :
        self.graph.create_node()
        return diamond.operand.accept(self)+1

    def visit_box(self, box, curr_world, agent) :
        return box.operand.accept(self)
    
    def visit_know(self, know, curr_world, agent) :
        return know.operand.accept(self)

    def visit_believe(self, believe, curr_world, agent) :
        believe.agent.visible_worlds.append(self.graph.n)
        self.graph.create_node()
        return believe.operand.accept(self)+1

    def render_graph(self, filename):
        self.graph.generate_graph(filename)