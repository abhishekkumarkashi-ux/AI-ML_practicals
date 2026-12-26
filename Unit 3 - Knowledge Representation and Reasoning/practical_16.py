"""Practical 16: Semantic network with forward chaining."""


class SemanticNetwork:
    def __init__(self):
        self.edges = {}
        self.rules = []

    def add_relation(self, source, relation, target):
        self.edges.setdefault(source, []).append((relation, target))

    def add_rule(self, source_relation, inferred_relation):
        self.rules.append((source_relation, inferred_relation))

    def forward_chain(self):
        inferred = []
        for source in list(self.edges):
            for relation, target in list(self.edges[source]):
                for source_relation, inferred_relation in self.rules:
                    if relation == source_relation:
                        edge = (target, inferred_relation, source)
                        if edge not in [(t, r, s) for t, rs in self.edges.items()
                                        for r, s in rs]:
                            self.add_relation(target, inferred_relation, source)
                            inferred.append(edge)
        return inferred


if __name__ == "__main__":
    network = SemanticNetwork()
    network.add_relation("sparrow", "is_a", "bird")
    network.add_relation("bird", "is_a", "animal")
    network.add_rule("is_a", "is_kind_of")
    print(network.forward_chain())
