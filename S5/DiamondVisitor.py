import ast
import S5.form_visitor  as visitor
from S5.graph import S5_States


class DiamondVisitor(visitor.FormulaVisitor) :
    
    def __init__(self) :
        self.n = 1
        #self.graph = S5_States()

    def visit_true(self ,cons, curr_world, agent = None) :
        return 0
    
    def visit_false(self ,cons, curr_world, agent = None) :
        return 0

    def visit_var(self, var, curr_world, agent = None) :
        return 0

    def visit_not(self, not_form, curr_world, agent = None) :
        return not_form.operand.accept(self,curr_world, agent)
    
    def visit_or(self, or_exp, curr_world, agent = None) :
        left = or_exp.left.accept(self,curr_world, agent)
        right = or_exp.right.accept(self,curr_world, agent)
        return max(left, right)
    
    def visit_and(self, and_exp, curr_world, agent = None) :
        left = and_exp.left.accept(self,curr_world, agent)
        right = and_exp.right.accept(self,curr_world, agent)
        return left+right

    def visit_diamond(self, diamond, curr_world, agent = None) :
        return diamond.operand.accept(self,curr_world, agent)+1

    def visit_box(self, box, curr_world, agent = None) :
        return box.operand.accept(self,curr_world, agent)
    
    def visit_know(self, know, curr_world, agent = None) :
        know.agent.imagined_worlds[curr_world].add(curr_world)
        return know.operand.accept(self,curr_world, agent)

    def visit_believe(self, believe, curr_world, agent = None) :
        believe.agent.imagined_worlds[curr_world].add(curr_world)
        believe.agent.imagined_worlds[curr_world].add(self.n)
        believe.agent.imagined_worlds[self.n].add(curr_world)
        self.n += 1
        result = believe.operand.accept(self,self.n-1,believe.agent)+1
        if agent == None or believe.agent == agent:
            for world in believe.agent.imagined_worlds[curr_world]:
                believe.agent.imagined_worlds[world].add(curr_world)
        
        return result

    def render_graph(self, filename):
        self.graph.generate_graph(filename)