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
        self.graph = SATTree() # a graph visitor is created to generate the graph of the formula

    def visit_var(self ,varexp, info, agent) :
        varname = str(varexp)
        if info is not  None :
            result = Bool(varname+"_"+str(info))
        else :
            result = Bool(varname)
        self.graph.create_node(str(result))
        return result
    
    def visit_true(self ,cons, info, agent) :
        self.graph.create_node('true')
        return True
    
    def visit_false(self ,cons, info, agent) :
        self.graph.create_node('false')
        return False

    def visit_not(self, notexp, info, agent) :
        self.graph.create_node('~')
        self.graph.create_edge(str(self.graph.cont-1))
        return Not(notexp.operand.accept(self, info, agent)) 

    def visit_and(self, andexp, info, agent) :
        label = str(self.graph.cont)
        self.graph.create_node('&')
        self.graph.create_edge(label)
        left = andexp.left.accept(self, info, agent)
        self.graph.create_edge(label)
        right = andexp.right.accept(self, info, agent)
        return And([left, right])

    def visit_or(self, orexp, info, agent) :
        label = str(self.graph.cont)
        self.graph.create_node('|')
        self.graph.create_edge(label)
        left = orexp.left.accept(self, info, agent)
        self.graph.create_edge(label)
        right = orexp.right.accept(self, info, agent)
        return  Or([left, right])

    def visit_box(self, boxexp, info, agent) :
        if str(boxexp) in self.result  : # we save the result here to avoid computing twice
            return self.result[str(boxexp)]
        else :
            label = str(self.graph.cont)
            self.graph.create_node('&')
            subform = boxexp.operand
            subforms = []
            for i in range(self.size) :
                self.graph.create_edge(label)
                subforms.append(subform.accept(self, i+1,agent))
            #subforms = [ subform.accept(self, i+1) for i in range(self.size) ]
            self.result[str(boxexp)] = And(subforms)
            return self.result[str(boxexp)]

    def visit_diamond(self, diamondexp, info, agent) :
        if str(diamondexp) in self.result  :
            return self.result[str(diamondexp)]
        else :
            label = str(self.graph.cont)
            self.graph.create_node('|')
            subform = diamondexp.operand
            subforms = []
            for i in range(self.size) :
                self.graph.create_edge(label)
                subforms.append(subform.accept(self, i+1,agent))
            #subforms = [ subform.accept(self, i+1) for i in range(self.size) ]
            self.result[str(diamondexp)] = Or(subforms)
            return self.result[str(diamondexp)]

    def visit_know(self, knowexp, info, agent) :
        # if str(knowexp) in self.result  :
        #     return self.result[str(knowexp)]
    # else :
        label = str(self.graph.cont)
        self.graph.create_node('&')
        subform = knowexp.operand
        subforms = []
        if agent is None:
            visible_worlds = knowexp.agent.visible_worlds
            if info not in visible_worlds:
                visible_worlds.append(info)
            #print("knowexp: ",knowexp,"\nagent: ",knowexp.agent,"\nvisible_worlds: ",visible_worlds, "\ninfo: ",info)
            for world in visible_worlds:
                self.graph.create_edge(label)
                subforms.append(subform.accept(self, world,agent))
        else:
            visible_worlds = agent.visible_worlds
            for world in visible_worlds:
                self.graph.create_edge(label)
                subforms.append(subform.accept(self, world,agent))
        self.result[str(knowexp)] = And(subforms)
        return self.result[str(knowexp)]
    
    def visit_believe(self, believeexp, info, agent) :
        label = str(self.graph.cont)
        self.graph.create_node('|')
        subform = believeexp.operand
        subforms = []
        visible_worlds = believeexp.agent.visible_worlds
        for world in visible_worlds:
            self.graph.create_edge(label)
            subforms.append(subform.accept(self, world, believeexp.agent))
        #subforms = [ subform.accept(self, i+1) for i in range(self.size) ]
        self.result[str(believeexp)] = Or(subforms)
        return self.result[str(believeexp)]