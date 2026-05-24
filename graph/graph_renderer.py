import networkx as nx


class GraphRenderer:

    def __init__(
        self,
        figure,
        canvas,
        graph_manager
    ):

        self.figure=figure
        self.canvas=canvas
        self.graph_manager=graph_manager

    def draw_graph(self):

        self.figure.clear()

        ax=self.figure.add_subplot(111)

        G=nx.Graph()

        for node in self.graph_manager.graph:

            G.add_node(node)

            for neighbor in self.graph_manager.graph[node]:

                G.add_edge(
                    node,
                    neighbor
                )

        if len(G.nodes)>0:

            pos=nx.spring_layout(G)

            nx.draw(
                G,
                pos,
                ax=ax,
                with_labels=True,
                node_size=2500
            )

        self.canvas.draw()