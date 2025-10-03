import asyncio
import json
import os
from pathlib import Path

from agents import Agent, Runner
from agents.mcp import MCPServerStdio
from dotenv import load_dotenv


async def main():
    """
    Main function to run the form filling agent.
    
    The agent uses openai-agents with MCP Playwright integration to:
    1. Load form data from a JSON file
    2. Navigate to the specified URL
    3. Fill the form fields with the data from the JSON file
    
    Usage:
        python main.py
    
    Then provide:
        - URL: The URL of the form to fill
        - JSON file path: Path to the JSON file containing form data
    """
    # Load environment variables
    load_dotenv()
    
    # Check for OpenAI API key
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY not found in environment variables.")
        print("Please create a .env file with your OpenAI API key or set it as an environment variable.")
        return
    
    # Get user inputs
    print("=== Form Filling Agent with OpenAI Agents + MCP Playwright ===\n")
    
    url = "http://localhost:5000"
    if not url:
        print("Error: URL is required")
        return
    
    json_file_path = "datos_formulario.json"  # For testing purposes, you can hardcode a path here
    if not json_file_path:
        print("Error: JSON file path is required")
        return
    
    # Validate JSON file exists
    json_path = Path(json_file_path)
    if not json_path.exists():
        print(f"Error: JSON file not found at {json_file_path}")
        return
    
    # Load JSON data to show the user what will be used
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            form_data = json.load(f)
        print(f"\n✓ Loaded form data from {json_file_path}")
        print(f"  Data: {json.dumps(form_data, indent=2, ensure_ascii=False)}\n")
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in file: {e}")
        return
    except Exception as e:
        print(f"Error reading JSON file: {e}")
        return
    
    # Initialize MCP Playwright server
    print("Initializing MCP Playwright server...\n")
    
    async with MCPServerStdio(
        name="Playwright Browser Automation",
        params={
            "command": "npx",
            "args": ["-y", "@playwright/mcp@latest"],
        },  client_session_timeout_seconds=30
    ) as mcp_server:
        
        # Create the agent with Playwright tools
        agent = Agent(
            name="Form Filling Agent",
            instructions=f"""You are a helpful assistant that fills web forms using browser automation.

You have access to Playwright browser automation tools through MCP.

Your task is to:
1. Navigate to the URL: {url}
2. Use the form data provided to fill the form fields
3. The form data is: {json.dumps(form_data, ensure_ascii=False)}

Instructions for filling the form:
- Use playwright_navigate to go to the URL
- Use playwright_screenshot to see the page structure if needed
- Use playwright_click to click on form fields
- Use playwright_fill to fill text inputs with the corresponding data from the JSON
- Try to match form field names/labels with the keys in the JSON data
- Be intelligent about mapping JSON keys to form fields (e.g., "nombre" -> name field, "email" -> email field)
- Take screenshots to verify your actions if needed
- If you encounter any errors, explain them clearly

IMPORTANT: Use the MCP Playwright tools available to you. Do not try to write code or use other methods.
""",
            mcp_servers=[mcp_server],
        )
        
        # Run the agent
        print("Starting form filling process...\n")
        print("=" * 60)
        
        try:
            result = await Runner.run(
                agent, 
                f"Please navigate to {url} and fill the form with the data from the JSON file."
            )
            
            print("\n" + "=" * 60)
            print("\n✓ Form filling completed!")
            print("\nAgent Response:")
            print(result.final_output)
            
        except Exception as e:
            print(f"\n✗ Error during form filling: {e}")
            print(f"Error type: {type(e).__name__}")


if __name__ == "__main__":
    asyncio.run(main())
