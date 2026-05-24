import tkinter as tk


class InfoPanel:

    def __init__(self, parent):

        # Traversal box
        tk.Label(
            parent,
            text="Traversal Information",
            font=("Arial",14,"bold")
        ).pack()

        self.info_text = tk.Text(
            parent,
            height=8,
            width=35,
            relief="solid",
            bd=2
        )
        self.info_text.pack(fill=tk.X,pady=5)

        # Adjacency list title
        tk.Label(
            parent,
            text="Adjacency List",
            font=("Arial",11,"bold")
        ).pack()

        self.adj_list = tk.Text(
            parent,
            height=8,
            width=35,
            relief="solid",
            bd=2
        )
        self.adj_list.pack(fill=tk.X,pady=5)

        # Matrix title
        tk.Label(
            parent,
            text="Adjacency Matrix",
            font=("Arial",11,"bold")
        ).pack()

        self.adj_matrix = tk.Text(
            parent,
            height=8,
            width=35,
            relief="solid",
            bd=2
        )
        self.adj_matrix.pack(fill=tk.BOTH,expand=True,pady=5)


    def update_info(self,text):
        self.info_text.insert(tk.END,text+"\n")


    def clear(self):
        self.info_text.delete(1.0,tk.END)


    def show_adjacency_list(self,graph):

        self.adj_list.delete(1.0,tk.END)

        for node in graph:
            neighbors=", ".join(graph[node])
            self.adj_list.insert(
                tk.END,
                f"{node} -> {neighbors}\n"
            )


    def show_adjacency_matrix(self,graph):

        self.adj_matrix.delete(1.0,tk.END)

        nodes=list(graph.keys())

        self.adj_matrix.insert(
            tk.END,
            "   "+" ".join(nodes)+"\n"
        )

        for i in nodes:

            row=i+" "

            for j in nodes:

                if j in graph[i]:
                    row+="1 "
                else:
                    row+="0 "

            self.adj_matrix.insert(
                tk.END,
                row+"\n"
            )