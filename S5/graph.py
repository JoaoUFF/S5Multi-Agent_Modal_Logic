from graphviz import Digraph
from graphviz import Graph

class SATTree():
    def __init__(self):
        self.graph = Digraph()
        self.graph.attr(rankdir='TB')  # Set the graph direction to top-bottom
        self.cont = 0

    def create_node(self, exp):
        label = str(self.cont)
        self.graph.node(label, str(exp))
        self.cont += 1

    def create_edge(self,label):
        self.graph.edge(label, str(self.cont))

    def generate_graph(self, filename):
        self.graph.render(filename, format='svg')

class S5_States():
    def __init__(self):
        self.frame = Graph()
        self.wolrds = []
        self.n = 0
        self.create_node()

    def create_node(self,agent = None):
        world = 's' + str(self.n)
        self.frame.node(world, world)
        self.n += 1
        visible_worlds = self.wolrds if agent is None else  agent.visible_worlds
        for w in visible_worlds:
            self.frame.edge(world, w)
        self.wolrds.append(world)

    def generate_graph(self, filename):
        self.frame.render(filename, format='svg')