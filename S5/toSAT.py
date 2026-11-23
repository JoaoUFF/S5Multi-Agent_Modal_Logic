import S5.AST_S5 as ast
import S5.form_visitor as visitor
from S5.graph import SATTree
from z3 import *


class ToSAT(visitor.FormulaVisitor) :
    """
        class to translate a S5 formula to a z3 Boolean formula
    """
    def __init__(self, size, g_mode = False) :
        self.size = size
        self.result = {} # a dictionary to save the results and avoid computing twice the same thing, this is used only in the case of E, A
        if g_mode:
            self.graph = SATTree() # a graph visitor is created to generate the graph of the formula

    def visit_var(self ,varexp, curr_world, agent) :
        varname = str(varexp)
        if curr_world is not  None :
            result = Bool(varname+"_"+str(curr_world))
        else :
            result = Bool(varname)
        if hasattr(self, 'graph'):
            self.graph.create_node(str(result))
        return result
    
    def visit_true(self ,cons, curr_world, agent) :
        if hasattr(self, 'graph'):
            self.graph.create_node('true')
        return True
    
    def visit_false(self ,cons, curr_world, agent) :
        if hasattr(self, 'graph'):
            self.graph.create_node('false')
        return False

    def visit_not(self, notexp, curr_world, agent) :
        if hasattr(self, 'graph'):
            self.graph.create_node('~')
            self.graph.create_edge(str(self.graph.cont-1))
        return Not(notexp.operand.accept(self, curr_world, agent)) 

    def visit_and(self, andexp, curr_world, agent) :
        return And(self.binary_visit(andexp, curr_world, agent, '&'))

    def visit_or(self, orexp, curr_world, agent) :
        return  Or(self.binary_visit(orexp, curr_world, agent, '|'))

    def visit_box(self, boxexp, curr_world, agent) :
        if str(boxexp) in self.result  : # we save the result here to avoid computing twice
            return self.result[str(boxexp)]
        else :
            self.result[str(boxexp)] = And(self.modal_visit(boxexp, range(self.size), '&', agent))
            return self.result[str(boxexp)]

    def visit_diamond(self, diamondexp, curr_world, agent) :
        if str(diamondexp) in self.result  :
            return self.result[str(diamondexp)]
        else :
            self.result[str(diamondexp)] = Or(self.modal_visit(diamondexp, range(self.size), '|', agent))
            return self.result[str(diamondexp)]

    def visit_know(self, knowexp, curr_world, agent) :
        # if str(knowexp) in self.result  :
        #     return self.result[str(knowexp)]
        # else :
        if agent is None:
            visible_worlds = knowexp.agent.visible_worlds
            if curr_world not in visible_worlds:
                visible_worlds.append(curr_world)
        else:
            visible_worlds = agent.visible_worlds
        result = self.modal_visit(knowexp, visible_worlds, '&', agent)
        self.result[str(knowexp)] = And(result) if len(result) > 1 else result[0]
        return self.result[str(knowexp)]
    
    def visit_believe(self, believeexp, curr_world, agent) :
        visible_worlds = believeexp.agent.visible_worlds
        self.result[str(believeexp)] = Or(self.modal_visit(believeexp, visible_worlds, '|', believeexp.agent))
        return self.result[str(believeexp)]

    def binary_visit(self, exp, curr_world, agent, op):
        if hasattr(self, 'graph'):
            label = str(self.graph.cont)
            self.graph.create_node(op)
            self.graph.create_edge(label)
        left = exp.left.accept(self, curr_world, agent)
        if hasattr(self, 'graph'):
            self.graph.create_edge(label)
        right = exp.right.accept(self, curr_world, agent)
        return [left,right]

    def modal_visit(self, exp, visible_worlds, op, agent):
        if hasattr(self, 'graph') and len(visible_worlds)>1:
            label = str(self.graph.cont)
            self.graph.create_node(op)
        subform = exp.operand
        subforms = []
        for world in visible_worlds:
            if hasattr(self, 'graph') and len(visible_worlds)>1:
                self.graph.create_edge(label)
            subforms.append(subform.accept(self, world, agent))
        return subforms