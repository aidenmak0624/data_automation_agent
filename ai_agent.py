import google.generativeai as genai
from typing import Dict, Optional
import json
import re
from dotenv import load_dotenv
import os

load_dotenv()

class CompanyDetectionAgent:
    def __init__(self):
        genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
        self.model = genai.GenerativeModel('gemini-2.5-pro')
    
    def detect_company(self, text_content: str, filename: str) -> Dict:
        """
        Detect company name from document using AI
        Returns: {
            'company_name': str,
            'confidence': float,
            'reasoning': str
        }
        """
        prompt = self._build_detection_prompt(text_content, filename)
        
        try:
            response = self.model.generate_content(prompt)
            result = self._parse_response(response.text)
            return result
        except Exception as e:
            return {
                'company_name': 'Unknown',
                'confidence': 0.0,
                'reasoning': f'Error: {str(e)}'
            }
    
    def _build_detection_prompt(self, text: str, filename: str) -> str:
        """Build prompt for company detection"""
        # Limit text to first 2000 characters for efficiency
        text_preview = text[:2000] if len(text) > 2000 else text
        
        prompt = f"""
You are an expert at identifying companies from documents. Analyze the following document and identify the company name.

FILENAME: {filename}

DOCUMENT CONTENT:
{text_preview}

INSTRUCTIONS:
1. Look for company names in headers, letterheads, signatures, or sender information
2. Prioritize official company names over individual names
3. Return the most prominent company mentioned
4. If multiple companies appear, return the one that seems to be the document OWNER (not recipient)
5. Use the official company name format (e.g., "Microsoft Corporation" not "microsoft")

Respond ONLY with valid JSON in this exact format:
{{
    "company_name": "Exact Company Name Here",
    "confidence": 0.95,
    "reasoning": "Brief explanation of how you identified this company"
}}

If you cannot confidently identify a company, use "Unknown" with confidence below 0.5.

JSON Response:
"""
        return prompt
    
    def _parse_response(self, response_text: str) -> Dict:
        """Parse AI response and extract JSON"""
        try:
            # Try to extract JSON from response
            json_match = re.search(r'\{[\s\S]*\}', response_text)
            if json_match:
                json_str = json_match.group()
                result = json.loads(json_str)
                
                # Validate required fields
                if 'company_name' in result and 'confidence' in result:
                    # Normalize company name
                    result['company_name'] = self._normalize_company_name(result['company_name'])
                    result['confidence'] = float(result['confidence'])
                    
                    if 'reasoning' not in result:
                        result['reasoning'] = 'AI detected company name'
                    
                    return result
        except Exception as e:
            pass
        
        # Fallback if parsing fails
        return {
            'company_name': 'Unknown',
            'confidence': 0.0,
            'reasoning': 'Failed to parse AI response'
        }
    
    def _normalize_company_name(self, company_name: str) -> str:
        """Normalize company name for consistency"""
        # Remove extra whitespace
        name = ' '.join(company_name.split())
        
        # Remove common suffixes for folder naming
        # But keep them in database for accuracy
        return name.strip()