
class QueryParser:
    """
    Parses natural language queries into structured JSON objects using Phi-2
    Handles intent recognition, entity extraction, and parameter identification
    """
    
    def __init__(self):
        self.model = Ollama(model="phi-2")  # Fast, sufficient for parsing
        self.prompt_template = self._create_prompt_template()
    
    def parse_query(self, query: str) -> ParsedQuery:
        """
        Converts natural language to structured query object
        Returns intent, entities, parameters, and context requirements
        """
        # Implementation uses few-shot prompting with examples
        # Fallback to rule-based parsing if LLM fails
