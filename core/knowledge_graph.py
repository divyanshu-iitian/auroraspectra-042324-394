from typing import List, Optional
import networkx as nx

class KnowledgeGraph:
    def __init__(self):
        self.graph = nx.DiGraph()
    
    def add_node(self, node_id: str, data: dict) -> None:
        """
        Adds a node to the knowledge graph.
        
        :param node_id: Unique identifier for the node
        :param data: Data associated with the node
        """
        if not self.graph.has_node(node_id):
            self.graph.add_node(node_id, **data)
        else:
            raise ValueError(f"Node {node_id} already exists in the graph.")
    
    def add_edge(self, from_node_id: str, to_node_id: str, relation_type: str) -> None:
        """
        Adds an edge between two nodes in the knowledge graph.
        
        :param from_node_id: Unique identifier for the source node
        :param to_node_id: Unique identifier for the destination node
        :param relation_type: The type of relationship between the nodes
        """
        if not (self.graph.has_node(from_node_id) and self.graph.has_node(to_node_id)):
            raise ValueError(f"Both nodes {from_node_id} and {to_node_id} must exist in the graph.")
        
        if not self.graph.has_edge(from_node_id, to_node_id):
            self.graph.add_edge(from_node_id, to_node_id, relation_type=relation_type)
        else:
            raise ValueError(f"Edge from {from_node_id} to {to_node_id} already exists in the graph.")
    
    def get_nodes(self) -> List[str]:
        """
        Returns a list of all node IDs in the knowledge graph.
        
        :return: List of node IDs
        """
        return list(self.graph.nodes)
    
    def get_edges(self) -> List[tuple]:
        """
        Returns a list of all edges in the knowledge graph.
        
        :return: List of tuples (source_node_id, target_node_id, relation_type)
        """
        return list(self.graph.edges(data=True))
    
    def remove_node(self, node_id: str) -> None:
        """
        Removes a node from the knowledge graph.
        
        :param node_id: Unique identifier for the node
        """
        if not self.graph.has_node(node_id):
            raise ValueError(f"Node {node_id} does not exist in the graph.")
        
        self.graph.remove_node(node_id)
    
    def remove_edge(self, from_node_id: str, to_node_id: str) -> None:
        """
        Removes an edge from the knowledge graph.
        
        :param from_node_id: Unique identifier for the source node
        :param to_node_id: Unique identifier for the destination node
        """
        if not (self.graph.has_node(from_node_id) and self.graph.has_node(to_node_id)):
            raise ValueError(f"Both nodes {from_node_id} and {to_node_id} must exist in the graph.")
        
        if not self.graph.has_edge(from_node_id, to_node_id):
            raise ValueError(f"Edge from {from_node_id} to {to_node_id} does not exist in the graph.")
        
        self.graph.remove_edge(from_node_id, to_node_id)
    
    def get_in_neighbors(self, node_id: str) -> List[str]:
        """
        Returns a list of in-neighbors for a given node.
        
        :param node_id: Unique identifier for the node
        :return: List of in-neighbor nodes
        """
        if not self.graph.has_node(node_id):
            raise ValueError(f"Node {node_id} does not exist in the graph.")
        
        return list(self.graph.predecessors(node_id))
    
    def get_out_neighbors(self, node_id: str) -> List[str]:
        """
        Returns a list of out-neighbors for a given node.
        
        :param node_id: Unique identifier for the node
        :return: List of out-neighbor nodes
        """
        if not self.graph.has_node(node_id):
            raise ValueError(f"Node {node_id} does not exist in the graph.")
        
        return list(self.graph.successors(node_id))
    
    def get_successor_edges(self, from_node_id: str) -> List[tuple]:
        """
        Returns a list of all successor edges for a given node.
        
        :param from_node_id: Unique identifier for the source node
        :return: List of tuples (source_node_id, target_node_id, relation_type)
        """
        if not self.graph.has_node(from_node_id):
            raise ValueError(f"Node {from_node_id} does not exist in the graph.")
        
        return [(from_node_id, to_node_id, data) for to_node_id, data in self.graph[from_node_id].items()]
    
    def get_predecessor_edges(self, from_node_id: str) -> List[tuple]:
        """
        Returns a list of all predecessor edges for a given node.
        
        :param from_node_id: Unique identifier for the source node
        :return: List of tuples (source_node_id, target_node_id, relation_type)
        """
        if not self.graph.has_node(from_node_id):
            raise ValueError(f"Node {from_node_id} does not exist in the graph.")
        
        return [(to_node_id, from_node_id, data) for to_node_id, data in self.graph.predecessors(from_node_id)]
    
    def clear_graph(self) -> None:
        """
        Clears all nodes and edges from the knowledge graph.
        """
        self.graph.clear()