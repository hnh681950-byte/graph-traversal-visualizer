import tkinter as tk

from graph.graph_manager import GraphManager
from graph.graph_renderer import GraphRenderer

from ui.controls import ControlsPanel
from ui.panels import InfoPanel
from ui.visualization import VisualizationPanel


class GraphTraversalApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Graph Traversal Visualizer"
        )

        self.root.geometry(
            "1600x900"
        )

        self.graph_manager = GraphManager()

        # Main container
        self.main_frame = tk.Frame(
            root
        )

        self.main_frame.pack(
            fill=tk.BOTH,
            expand=True
        )

        # Left controls
        self.left_panel = tk.Frame(
            self.main_frame,
            width=220,
            bg="#2c3e50"
        )

        self.left_panel.pack(
            side=tk.LEFT,
            fill=tk.Y
        )

        self.left_panel.pack_propagate(
            False
        )

        # Right area
        self.right_panel = tk.Frame(
            self.main_frame
        )

        self.right_panel.pack(
            side=tk.RIGHT,
            fill=tk.BOTH,
            expand=True
        )

        # Graph area
        self.visualization = VisualizationPanel(
            self.right_panel,
            self.graph_manager
        )

        self.renderer = GraphRenderer(
            self.visualization.figure,
            self.visualization.canvas,
            self.graph_manager
        )

        # Info panel
        self.info_panel = InfoPanel(
            self.right_panel
        )

        # Buttons
        self.controls = ControlsPanel(
            self.left_panel,
            self.graph_manager,
            self.renderer,
            self.info_panel
        )


def main():

    root = tk.Tk()

    GraphTraversalApp(root)

    root.mainloop()


if __name__ == "__main__":
    main()