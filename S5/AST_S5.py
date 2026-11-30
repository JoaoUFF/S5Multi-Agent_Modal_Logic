"""
This is the AST class hierarchy for S5
"""

from abc import ABC, abstractmethod
from collections import defaultdict

# Base class for all logical formulas
class Form(ABC):

    def __eq__(self, other) :
        return str(self) == str(other)

    @abstractmethod
    def __str__(self):
        pass

    @abstractmethod
    def accept(visitor) :
        pass

class Agent():

    __agents = {}

    def __new__(cls, name):
        if name in cls.__agents:
            return cls.__agents[name]
        instance = super(Agent, cls).__new__(cls)
        cls.__agents[name] = instance
        return instance

    def __init__(self, name) :
        if hasattr(self, 'name'):
            return
        self.name = name
        self.visible_worlds = [0]
        self.imagined_worlds = defaultdict(set)
        self.related_worlds = {0}
        self.curr = 0
    
    def __str__(self):
        return self.name

    def __eq__(self, other) :
        return str(self) == str(other)

# Represents a variable, e.g., "p" or "q"
class Var(Form):
    def __init__(self, name) :
        self.name = name

    def __str__(self):
        return self.name
    
    def accept(self, visitor, info=None,agent=None) :
        return visitor.visit_var(self, info, agent)


# Represents a constant
class Constant(Form):
    def __init__(self, value=None):
        self.value = value

    def __str__(self):
        return self.value

    def accept(self, visitor, info=None,agent=None) :
        pass

class Top(Constant) :
   def __str__(self) :
       return "True"
   
   def accept(self, visitor,  info=None,agent=None) :
       return visitor.visit_true(self, info, agent)
   
class Bot(Constant) :
    def __str__(self) :
       return "False"
    
    def accept(self, visitor,  info=None,agent=None) :
       return visitor.visit_false(self, info, agent)


# Base class for unary operations
class UnaryOperation(Form):
    def __init__(self, operand):
        self.operand = operand

    def accept(self, visitor, info=None,agent=None) :
        pass
       

# Unary operation 
class Not(UnaryOperation):
    def __str__(self):
        return f"not {self.operand}"

    def accept(self, visitor, info=None,agent=None) :
        return visitor.visit_not(self, info, agent)


# Unary operation for box
class Box(UnaryOperation):
    def __str__(self):
        return f"A {self.operand}"

    def accept(self, visitor, info=None,agent=None) :
        return visitor.visit_box(self, info, agent)

# Unary operation for diamond
class Diamond(UnaryOperation):
    def __str__(self):
        return f"E {self.operand}"

    def accept(self, visitor, info=None,agent=None) :
        return visitor.visit_diamond(self, info, agent)
    
class Know(UnaryOperation):
    def __init__(self,agent, operand):
        self.agent = agent
        self.operand = operand

    def __str__(self):
        return f"K {self.agent} {self.operand}"

    def accept(self, visitor, info=None,agent=None) :
        return visitor.visit_know(self, info, agent)

class Believe(UnaryOperation):
    def __init__(self,agent, operand):
        self.agent = agent
        self.operand = operand

    def __str__(self):
        return f"B {self.agent} {self.operand}"

    def accept(self, visitor, info=None,agent=None) :
        return visitor.visit_believe(self, info, agent)
   
   
# Base class for binary operations
class BinaryOperation(Form):
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def accept(self, visitor, info=None,agent=None) :
        pass


# Binary operation for and
class And(BinaryOperation):
    def __str__(self):
        return f"({self.left} & {self.right})"

    def accept(self, visitor, info=None,agent=None) :
        return visitor.visit_and(self, info, agent)

# Binary operation for or
class Or(BinaryOperation):
    def __str__(self):
        return f"({self.left} | {self.right})"

    def accept(self, visitor, info=None,agent=None) :
        return visitor.visit_or(self, info, agent)

class Implication(BinaryOperation):
    def __str__(self):
        return f"({self.left} -> {self.right})"

    def accept(self, visitor, info=None,agent=None) :
        return visitor.visit_implication(self, info, agent)