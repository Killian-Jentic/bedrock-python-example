#!/usr/bin/env python3
"""
Working example of using AWS Bedrock with Claude directly via boto3.
This bypasses Claude Code CLI's prompt caching issues.
"""

import json
import os
import sys
import boto3
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def call_bedrock_claude(prompt: str) -> str:
    """Call Claude via AWS Bedrock."""

    # Get configuration from environment
    region = os.getenv('AWS_REGION', 'eu-west-1')
    model_id = os.getenv('ANTHROPIC_MODEL', 'anthropic.claude-3-haiku-20240307-v1:0')
    profile = os.getenv('AWS_PROFILE', 'default')

    # Create Bedrock client
    session = boto3.Session(profile_name=profile, region_name=region)
    bedrock = session.client('bedrock-runtime')

    # Prepare request
    request_body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 4096,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    # Call Bedrock
    response = bedrock.invoke_model(
        modelId=model_id,
        body=json.dumps(request_body)
    )

    # Parse response
    response_body = json.loads(response['body'].read())
    return response_body['content'][0]['text']

def main():
    if len(sys.argv) < 2:
        print("Usage: python bedrock_example.py 'Your prompt here'")
        sys.exit(1)

    prompt = ' '.join(sys.argv[1:])

    print(f"Prompt: {prompt}")
    print("-" * 50)

    try:
        response = call_bedrock_claude(prompt)
        print(response)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
