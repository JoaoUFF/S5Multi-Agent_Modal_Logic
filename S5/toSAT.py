import S5.AST_S5 as ast
import S5.form_visitor as visitor
from S5.graph import SATTree
from z3 import *


class ToSAT(visitor.FormulaVisitor) :
    """
        class to translate a S5 formula to a z3 Boolean formula
    """
    def __init__(self, size) :
        self.size = size
        self.result = {} # a dictionary to save the results and avoid computing twice the same thing, this is used only in the case of E, A
        self.curr_op = False

    def visit_var(self ,varexp, curr_world, agent) :
        if varexp is None: return
        varname = str(varexp)
        result = Bool(varname+"_"+str(curr_world))
        return result
    
    def visit_true(self ,cons, curr_world, agent) :
        return True
    
    def visit_false(self ,cons, curr_world, agent) :
        return False

    def visit_not(self, notexp, curr_world, agent) :
        result = notexp.operand.accept(self, curr_world, agent)
        if result is None: return
        return Not(result) 

    def visit_and(self, andexp, curr_world, agent) :
        result = self.binary_visit(andexp, curr_world, agent)
        if result is None: return
        return And(result)

    def visit_or(self, orexp, curr_world, agent) :
        result = self.binary_visit(orexp, curr_world, agent)
        if result is None: return
        return  Or(result)

    def visit_know(self, knowexp, curr_world, agent) :
        if agent == knowexp.agent:
            visible_worlds = knowexp.agent.imagined_worlds.get(agent.curr,set())
        else:
            visible_worlds = knowexp.agent.imagined_worlds.get(curr_world, set())
            if self.curr_op:
                visible_worlds.add(curr_world)
            if not visible_worlds: return

        aux = self.curr_op
        self.curr_op = True

        result = self.modal_visit(knowexp, visible_worlds, knowexp.agent)
        self.curr_op = aux
        if result == []: return
        self.result[str(knowexp)] = And(result) if len(result) > 1 else result[0]
        return self.result[str(knowexp)]

    def visit_believe(self, believeexp, curr_world, agent) :
        if agent != believeexp.agent and curr_world not in believeexp.agent.imagined_worlds.get(believeexp.agent.curr, set()):
            believeexp.agent.curr = curr_world
        visible_worlds = believeexp.agent.imagined_worlds.get(believeexp.agent.curr, set())
        if not visible_worlds: return
        self.curr_op = False

        result = self.modal_visit(believeexp, visible_worlds, believeexp.agent)
        if result == []: return
        self.result[str(believeexp)] = Or(result) if len(result) > 1 else result[0]
        return self.result[str(believeexp)]

    def binary_visit(self, exp, curr_world, agent):
        left = exp.left.accept(self, curr_world, agent)
        right = exp.right.accept(self, curr_world, agent)
        if left is None or right is None:
            return
        return [left,right]

    def modal_visit(self, exp, visible_worlds, agent):
        subform = exp.operand
        subforms = []
        for world in visible_worlds:
            result = subform.accept(self, world, agent)
            if result is None: continue
            subforms.append(result)
        return subforms