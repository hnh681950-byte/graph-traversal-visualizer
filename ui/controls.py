import tkinter as tk
from tkinter import simpledialog

from algorithms.bfs import bfs
from algorithms.dfs import dfs


class ControlsPanel:

    def __init__(
        self,
        parent,
        graph_manager,
        renderer,
        info_panel
    ):

        self.graph_manager = graph_manager
        self.renderer = renderer
        self.info_panel = info_panel

        title = tk.Label(
            parent,
            text="CONTROLS",
            bg="#2c3e50",
            fg="white",
            font=("Arial",14,"bold")
        )

        title.pack(pady=10)

        tk.Button(
            parent,
            text="Add Node",
            bg="#3498db",
            command=self.add_node
        ).pack(fill=tk.X,pady=3,padx=10)

        tk.Button(
            parent,
            text="Add Edge",
            bg="#2ecc71",
            command=self.add_edge
        ).pack(fill=tk.X,pady=3,padx=10)

        tk.Button(
            parent,
            text="Run BFS",
            bg="#f39c12",
            command=self.run_bfs
        ).pack(fill=tk.X,pady=3,padx=10)

        tk.Button(
            parent,
            text="Run DFS",
            bg="#9b59b6",
            command=self.run_dfs
        ).pack(fill=tk.X,pady=3,padx=10)

        tk.Button(
            parent,
            text="Clear Graph",
            bg="#e74c3c",
            command=self.clear_graph
        ).pack(fill=tk.X,pady=3,padx=10)

    def add_node(self):

        node = simpledialog.askstring(
            "Node",
            "Enter node:"
        )

        if node:

            self.graph_manager.add_node(node)

            self.renderer.draw_graph()

            self.info_panel.show_adjacency_list(
                self.graph_manager.graph
            )

            self.info_panel.show_adjacency_matrix(
                self.graph_manager.graph
            )

    def add_edge(self):

        u = simpledialog.askstring(
            "Node",
            "Enter first node:"
        )

        v = simpledialog.askstring(
            "Node",
            "Enter second node:"
        )

        if u and v:

            self.graph_manager.add_edge(u, v)

            self.renderer.draw_graph()

            self.info_panel.show_adjacency_list(
                self.graph_manager.graph
            )

            self.info_panel.show_adjacency_matrix(
                self.graph_manager.graph
            )

    def run_bfs(self):

        if len(self.graph_manager.graph)==0:
            return

        start = list(
            self.graph_manager.graph.keys()
        )[0]

        order = bfs(
            self.graph_manager.graph,
            start
        )

        self.info_panel.clear()

        for step in order:

            if isinstance(step, dict):

                self.info_panel.update_info(
                    f"Visited: {step['node']}"
                )

            else:

                self.info_panel.update_info(
                    f"Visited: {step}"
                )

    def run_dfs(self):

        if len(self.graph_manager.graph)==0:
            return

        start = list(
            self.graph_manager.graph.keys()
        )[0]

        order = dfs(
            self.graph_manager.graph,
            start
        )

        self.info_panel.clear()

        for step in order:

            if isinstance(step, dict):

                self.info_panel.update_info(
                    f"Visited: {step['node']}"
                )

            else:

                self.info_panel.update_info(
                    f"Visited: {step}"
                )

    def clear_graph(self):

        self.graph_manager.graph.clear()

        self.renderer.draw_graph()

        self.info_panel.clear()