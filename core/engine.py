class Engine:
    """
    The core engine class for processing documents, extracting entities, and building knowledge graphs.
    """

    def __init__(self):
        """
        Initializes the Engine with necessary components.
        """
        self.document_ingestion = None
        self.text_analysis = None
        self.entity_extraction = None
        self.relationship_modeling = None
        self.knowledge_graph = None

    def set_document_ingestion(self, ingestion):
        """
        Sets the document ingestion component.

        Args:
            ingestion (DocumentIngestion): The document ingestion component.
        """
        self.document_ingestion = ingestion

    def set_text_analysis(self, analysis):
        """
        Sets the text analysis component.

        Args:
            analysis (TextAnalysis): The text analysis component.
        """
        self.text_analysis = analysis

    def set_entity_extraction(self, extraction):
        """
        Sets the entity extraction component.

        Args:
            extraction (EntityExtraction): The entity extraction component.
        """
        self.entity_extraction = extraction

    def set_relationship_modeling(self, modeling):
        """
        Sets the relationship modeling component.

        Args:
            modeling (RelationshipModeling): The relationship modeling component.
        """
        self.relationship_modeling = modeling

    def set_knowledge_graph(self, graph):
        """
        Sets the knowledge graph component.

        Args:
            graph (KnowledgeGraph): The knowledge graph component.
        """
        self.knowledge_graph = graph

    def run(self, document_data):
        """
        Runs the entire processing pipeline from ingestion to building the knowledge graph.

        Args:
            document_data (dict): The document data to be processed.

        Returns:
            dict: The built knowledge graph.
        """
        # Step 1: Ingest document
        document = self.document_ingestion.ingest(document_data)

        # Step 2: Analyze text
        analysis_results = self.text_analysis.analyze(document.content)

        # Step 3: Extract entities
        entities = self.entity_extraction.extract(analysis_results)

        # Step 4: Model relationships
        relationships = self.relationship_modeling.model(entities)

        # Step 5: Build knowledge graph
        knowledge_graph = self.knowledge_graph.build(relationships)

        return knowledge_graph