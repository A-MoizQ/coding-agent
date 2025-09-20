
class ModelSwitcher:
    """
    Intelligently selects between Phi-2 and Mistral-7B based on:
    - Task complexity
    - Context size requirements
    - Available system resources
    """
    
    def select_model(self, task_complexity: str, context_size: int) -> str:
        """
        Decision logic:
        - Phi-2: Simple tasks, small context (<2K tokens), low complexity
        - Mistral-7B: Complex tasks, large context (>2K tokens), high complexity
        """
        if task_complexity == "simple" and context_size < 2000:
            return "phi-2"
        else:
            return "mistral"
