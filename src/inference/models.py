
class ModelInference:
    """
    Manages local model inference with Ollama:
    - Phi-2 (2.7B parameters) for fast, simple tasks
    - Mistral-7B (7B parameters) for complex, context-heavy tasks
    """
    
    def __init__(self):
        self.phi2 = Ollama(model="phi-2")
        self.mistral = Ollama(model="mistral")
    
    def infer(self, prompt: str, model: str, max_tokens: int = 2000):
        """
        Executes inference with specified model
        Handles token limits and memory management
        """
