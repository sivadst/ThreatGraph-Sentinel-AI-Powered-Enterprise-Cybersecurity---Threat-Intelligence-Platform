import requests
import json

class MitreMapper:
    """
    If Ollama/Mistral is available, uses it for semantic mapping.
    Otherwise uses an extractive heuristic approach.
    """
    def __init__(self, ollama_url="http://localhost:11434"):
        self.ollama_url = ollama_url
        self.is_available = self._check_ollama()
        
    def _check_ollama(self):
        try:
            r = requests.get(self.ollama_url)
            return r.status_code == 200
        except:
            return False

    def map_event(self, event_text: str) -> dict:
        if self.is_available:
            try:
                # Basic zero-shot mapping
                prompt = f"Analyze this security event and map it to a MITRE ATT&CK Tactic and Technique. Output JSON with 'tactic' and 'technique' keys only. Event: {event_text}"
                
                payload = {
                    "model": "mistral",
                    "prompt": prompt,
                    "stream": False,
                    "format": "json"
                }
                
                response = requests.post(f"{self.ollama_url}/api/generate", json=payload, timeout=5)
                if response.status_code == 200:
                    result = response.json().get("response", "{}")
                    parsed = json.loads(result)
                    return {
                        "tactic": parsed.get("tactic", "Unknown"),
                        "technique": parsed.get("technique", "Unknown")
                    }
            except Exception as e:
                print(f"Ollama inference failed, falling back: {e}")
                
        # Extractive fallback
        return self._heuristic_mapping(event_text)
        
    def _heuristic_mapping(self, text: str) -> dict:
        text = text.lower()
        if "cmd.exe" in text or "powershell" in text:
            return {"tactic": "Execution", "technique": "T1059"}
        elif "phishing" in text or "invoice.pdf" in text:
            return {"tactic": "Initial Access", "technique": "T1566"}
        elif "service" in text and "create" in text:
            return {"tactic": "Persistence", "technique": "T1543"}
        elif "connection" in text and "outbound" in text:
            return {"tactic": "Command and Control", "technique": "T1071"}
        elif "large data" in text or "bytes_out" in text:
            return {"tactic": "Exfiltration", "technique": "T1041"}
        else:
            return {"tactic": "Unknown", "technique": "Unknown"}
