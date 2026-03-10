#!/usr/bin/env python3
"""
Simple LLM Output Parser Example

This script demonstrates basic parsing of LLM output to extract structured information.
"""

import json
import re

def parse_llm_output(output_text):
    """
    Parse LLM output to extract structured information.

    Args:
        output_text (str): The raw output from the LLM

    Returns:
        dict: Parsed information
    """
    parsed_data = {}

    # Example 1: Extract JSON-like structure
    json_match = re.search(r'\{.*\}', output_text, re.DOTALL)
    if json_match:
        try:
            parsed_data['json_data'] = json.loads(json_match.group())
        except json.JSONDecodeError:
            parsed_data['json_error'] = 'Invalid JSON found'

    # Example 2: Extract key-value pairs
    kv_pairs = re.findall(r'(\w+):\s*([^\n]+)', output_text)
    if kv_pairs:
        parsed_data['key_values'] = dict(kv_pairs)

    # Example 3: Extract summary
    summary_match = re.search(r'Summary:\s*(.+)', output_text, re.IGNORECASE)
    if summary_match:
        parsed_data['summary'] = summary_match.group(1).strip()

    return parsed_data

# Example usage
if __name__ == "__main__":
    # Simulated LLM output
    llm_output = """
    Here is the analysis of the text:

    {
        "sentiment": "positive",
        "confidence": 0.85,
        "keywords": ["great", "excellent", "amazing"]
    }

    Key findings:
    Topic: Product Review
    Rating: 5 stars
    Length: 150 words

    Summary: This is a highly positive review highlighting the product's excellent quality.
    """

    parsed = parse_llm_output(llm_output)
    print("Parsed LLM Output:")
    print(json.dumps(parsed, indent=2))