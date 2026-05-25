import tkinter as tk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


class VisualizationPanel:

    def __init__(self, parent, graph_manager):

        self.parent = parent
        self.graph_manager = graph_manager

        self.frame = tk.Frame(parent)
        self.frame.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        self.figure = Figure(
            figsize=(8, 8),
            dpi=100
        )

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=self.frame
        )

        self.canvas.draw()

        self.canvas.get_tk_widget().pack(
            fill=tk.BOTH,
            expand=True
        )