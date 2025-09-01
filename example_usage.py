#!/usr/bin/env python3
"""
Example usage of TA-X package

This file demonstrates how to use the TA-X package to interact with X (Twitter) platform.
"""

import asyncio
import os
from ta_x import setup,XAgent

# Example 1: Basic Setup and Usage
async def basic_example():
    """Basic example showing setup and simple usage."""
    print("=== Basic Example ===")
    
    # Setup authentication (you can also use environment variables)
    setup(
        x_auth_token="your_x_auth_token_here",
        x_ct0="your_x_ct0_token_here", 
        openai_api_key="your_openai_api_key_here",
        rapid_api_key="your_rapid_api_key_here"
    )
    agent = XAgent()

    # Use the global agent instance
    result = await agent.run("Post this: Hello X world from TA-X!")
    print(f"Post result: {result}")
    
    # Get trending topics
    trends_result = await agent.run("What's trending on X?")
    print(f"Trends result: {trends_result}")

# Example 2: Using XAgent Class Directly
async def agent_class_example():
    """Example using XAgent class directly."""
    print("\n=== XAgent Class Example ===")
    
    # Create agent with custom credentials
    custom_agent = XAgent(
        auth_token="your_x_auth_token_here",
        ct0="your_x_ct0_token_here"
    )
    
    # Create a post
    result = await custom_agent.run("Create a post about AI and social media")
    print(f"Custom agent post result: {result}")
    
    # Like the latest post
    like_result = await custom_agent.run("Like the latest post")
    print(f"Like result: {like_result}")

# Example 3: Advanced Operations
async def advanced_operations():
    """Example of advanced operations."""
    print("\n=== Advanced Operations ===")
    
    # Post content
    await agent.run("Post this: Excited to share my new project! #AI #SocialMedia")
    
    # Like a specific user's latest post
    await agent.run("Like the latest post of elonmusk")
    
    # Retweet a specific user's second latest post
    await agent.run("Retweet the second latest post of elonmusk")
    
    # Get user details
    user_result = await agent.run("Get user details for elonmusk")
    print(f"User details: {user_result}")
    
    # Unlike a post
    await agent.run("Unlike the latest post")

# Example 4: Using execute_x_task Function
async def execute_task_example():
    """Example using the execute_x_task function."""
    print("\n=== Execute Task Example ===")
    
    # Execute various tasks
    tasks = [
        "Post this: Another test post from TA-X!",
        "What's trending?",
        "Get user details for elonmusk",
        "Like the latest post"
    ]
    
    for task in tasks:
        result = await execute_x_task(task)
        print(f"Task: {task}")
        print(f"Result: {result}\n")

# Example 5: Error Handling
async def error_handling_example():
    """Example showing error handling."""
    print("\n=== Error Handling Example ===")
    
    try:
        # This will fail if credentials are not set
        result = await agent.run("Post this: Test post")
        print(f"Success: {result}")
    except Exception as e:
        print(f"Error occurred: {e}")
        print("Make sure to set up authentication tokens first!")

# Example 6: Environment Variables Setup
def environment_setup_example():
    """Example showing how to use environment variables."""
    print("\n=== Environment Variables Setup ===")
    
    # Set environment variables (in practice, you'd set these in your shell)
    os.environ["X_AUTH_TOKEN"] = "your_x_auth_token_here"
    os.environ["X_CT0"] = "your_x_ct0_token_here"
    os.environ["OPENAI_API_KEY"] = "your_openai_api_key_here"
    os.environ["RAPID_API_KEY"] = "your_rapid_api_key_here"
    
    # Now you can use the agent without explicit setup
    print("Environment variables set. You can now use agent.run() directly.")

# Example 7: CLI Usage Examples
def cli_examples():
    """Examples of CLI usage."""
    print("\n=== CLI Usage Examples ===")
    
    cli_commands = [
        "# Setup authentication",
        "ta-x setup --x-auth-token 'your_token' --x-ct0 'your_ct0' --openai-key 'your_key' --rapid-api-key 'your_rapid_key'",
        "",
        "# Create a post",
        "ta-x post 'Hello X world!'",
        "",
        "# Like the latest post",
        "ta-x like",
        "",
        "# Like a specific user's latest post",
        "ta-x like --username elonmusk",
        "",
        "# Get trending topics",
        "ta-x trends",
        "",
        "# Get user details",
        "ta-x user-details elonmusk",
        "",
        "# Show current configuration",
        "ta-x config"
    ]
    
    for command in cli_commands:
        print(command)

# Example 8: Available Tools
def show_available_tools():
    """Show available tools and their descriptions."""
    print("\n=== Available Tools ===")
    
    tools = agent.get_available_tools()
    descriptions = agent.get_tool_descriptions()
    
    for tool in tools:
        print(f"• {tool}: {descriptions.get(tool, 'No description available')}")

# Main function to run all examples
async def main():
    """Run all examples."""
    print("TA-X Package Examples")
    print("=" * 50)
    
    # Show available tools first
    show_available_tools()
    
    # CLI examples (no async needed)
    cli_examples()
    
    # Environment setup example
    environment_setup_example()
    
    # Note: The following examples require valid authentication tokens
    print("\n" + "=" * 50)
    print("NOTE: The following examples require valid authentication tokens.")
    print("Uncomment the lines below and add your tokens to test them.")
    print("=" * 50)
    
    # Uncomment the following lines to run the examples:
    # await basic_example()
    # await agent_class_example()
    # await advanced_operations()
    # await execute_task_example()
    # await error_handling_example()

if __name__ == "__main__":
    # Run the examples
    asyncio.run(main()) 