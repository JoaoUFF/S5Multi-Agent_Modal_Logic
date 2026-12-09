from abc import ABC, abstractmethod

class FormulaVisitor(ABC):

    @abstractmethod
    def visit_var(self, var) :
        pass

    @abstractmethod
    def visit_or(self, conj) :
        pass

    @abstractmethod
    def visit_and(self, disj) :
        pass

    @abstractmethod
    def visit_not(self, neg) :
        pass

    @abstractmethod
    def visit_know(self, know) :
        pass

    @abstractmethod
    def visit_believe(self, diamond) :
        pass
