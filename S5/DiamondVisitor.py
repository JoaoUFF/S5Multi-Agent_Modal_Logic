import ast
import S5.form_visitor  as visitor
from S5.graph import S5_States


class DiamondVisitor(visitor.FormulaVisitor) :
    
    def __init__(self) :
        self.n = 1
        #self.graph = S5_States()

    def visit_true(self ,cons, curr_world, agent) :
        return 0
    
    def visit_false(self ,cons, curr_world, agent) :
        return 0

    def visit_var(self, var, curr_world, agent) :
        return 0

    def visit_not(self, not_form, curr_world, agent) :
        return not_form.operand.accept(self,curr_world)
    
    def visit_or(self, or_exp, curr_world, agent) :
        left = or_exp.left.accept(self,curr_world)
        right = or_exp.right.accept(self,curr_world)
        return max(left, right)
    
    def visit_and(self, and_exp, curr_world, agent) :
        left = and_exp.left.accept(self,curr_world)
        right = and_exp.right.accept(self,curr_world)
        return left+right

    def visit_diamond(self, diamond, curr_world, agent) :
        return diamond.operand.accept(self,curr_world)+1

    def visit_box(self, box, curr_world, agent) :
        return box.operand.accept(self,curr_world)
    
    def visit_know(self, know, curr_world, agent) :
        return know.operand.accept(self,curr_world)

    def visit_believe(self, believe, curr_world, agent) :
        believe.agent.visible_worlds.append(self.n) if curr_world is None else believe.agent.imagined_worlds.append(self.n)
        self.n += 1
        return believe.operand.accept(self,self.n)+1

    def render_graph(self, filename):
        self.graph.generate_graph(filename)