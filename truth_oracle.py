# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *

class TruthOracle(gl.Contract):
    """
    A reusable architectural primitive for a decentralized, subjective oracle.
    Uses GenLayer's Equivalence Principle to allow diverse LLM validators to 
    reach an on-chain consensus regarding unstructured web content.
    """
    resolved: bool
    outcome_result: str
    evidence_url: str

    def __init__(self):
        # Initialize explicit state types safely
        self.resolved = False
        self.outcome_result = "Pending"
        self.evidence_url = ""

    @gl.public.write
    def resolve_market(self, url: str, question: str):
        """
        Triggers non-deterministic web fetching and AI adjudication.
        """
        # Isolation of non-deterministic operations
        def fetch_and_evaluate():
            # 1. Native rendering of target website content as HTML
            web_data = gl.nondet.web.render(url, mode='html')
            
            # 2. Construct the logical prompt for validator node LLMs
            prompt = f"""
            Analyze the following web content:
            {web_data}
            
            Based strictly on the content above, answer this question: {question}
            Respond with exactly one word: 'YES' or 'NO'. If the data is inconclusive, respond 'UNKNOWN'.
            """
            # 3. Call the model via Bradbury's non-deterministic prompt engine
            return gl.nondet.exec_prompt(prompt)
        
        # Enforce strict equivalence agreement across all validating LLMs
        consensus_answer = gl.eq_principle.strict_eq(fetch_and_evaluate)
        
        # Mutate the blockchain state securely upon unanimous consensus
        self.outcome_result = consensus_answer
        self.evidence_url = url
        self.resolved = True

    @gl.public.view
    def get_market_status(self) -> str:
        """
        Read-only state accessor.
        """
        if not self.resolved:
            return "Market is still open and unresolved."
        return f"Market Resolved! Result: {self.outcome_result}. Source: {self.evidence_url}"
