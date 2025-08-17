"""
XAgent Integration Test
Tests the XAgent adapter functionality without external dependencies
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from agents.xagent_adapter import XAgentAdapter, initialize_xagent, create_xagent_react, XAgentExecutor


class MockLLM:
    """Mock LLM for testing"""
    def __init__(self, model_name="gpt-3.5-turbo"):
        self.model_name = model_name
        self.streaming = False
        self.callbacks = []


class MockTool:
    """Mock tool for testing"""
    def __init__(self, name, description="Mock tool"):
        self.name = name
        self.description = description


def test_xagent_adapter():
    """Test XAgent adapter basic functionality"""
    print("Testing XAgent Adapter...")
    
    # Create mock components
    mock_llm = MockLLM()
    mock_tools = [MockTool("search"), MockTool("calculator")]
    
    try:
        # Test XAgentAdapter initialization
        adapter = XAgentAdapter(
            tools=mock_tools,
            model=mock_llm,
            verbose=True
        )
        print("[PASS] XAgentAdapter initialized successfully")
        
        # Test run method
        result = adapter.run("Test query")
        print(f"[PASS] XAgentAdapter.run() result: {result}")
        
        return True
        
    except Exception as e:
        print(f"[FAIL] XAgentAdapter test failed: {e}")
        return False


def test_initialize_xagent():
    """Test initialize_xagent function"""
    print("\nTesting initialize_xagent...")
    
    mock_llm = MockLLM()
    mock_tools = [MockTool("search")]
    
    try:
        agent = initialize_xagent(
            tools=mock_tools,
            llm=mock_llm,
            agent_type="CHAT_CONVERSATIONAL_REACT_DESCRIPTION",
            verbose=True
        )
        print("[PASS] initialize_xagent successful")
        
        # Test agent execution
        result = agent.run("Hello XAgent")
        print(f"[PASS] Agent execution result: {result}")
        
        return True
        
    except Exception as e:
        print(f"[FAIL] initialize_xagent test failed: {e}")
        return False


def test_create_xagent_react():
    """Test create_xagent_react function"""
    print("\nTesting create_xagent_react...")
    
    mock_llm = MockLLM()
    mock_tools = [MockTool("search")]
    
    try:
        agent = create_xagent_react(mock_llm, mock_tools)
        print("[PASS] create_xagent_react successful")
        
        return True
        
    except Exception as e:
        print(f"[FAIL] create_xagent_react test failed: {e}")
        return False


def test_xagent_executor():
    """Test XAgentExecutor"""
    print("\nTesting XAgentExecutor...")
    
    mock_llm = MockLLM()
    mock_tools = [MockTool("search")]
    
    try:
        agent = create_xagent_react(mock_llm, mock_tools)
        executor = XAgentExecutor(agent=agent, tools=mock_tools, verbose=True)
        print("[PASS] XAgentExecutor initialized successfully")
        
        return True
        
    except Exception as e:
        print(f"[FAIL] XAgentExecutor test failed: {e}")
        return False


async def test_async_streaming():
    """Test async streaming functionality"""
    print("\nTesting async streaming...")
    
    mock_llm = MockLLM()
    mock_tools = [MockTool("search")]
    
    try:
        agent = create_xagent_react(mock_llm, mock_tools)
        executor = XAgentExecutor(agent=agent, tools=mock_tools, verbose=True)
        
        event_count = 0
        async for event in executor.astream_events({"input": "test"}, version="v1"):
            event_count += 1
            if event_count > 10:  # Limit for testing
                break
                
        print(f"[PASS] Async streaming test completed, processed {event_count} events")
        return True
        
    except Exception as e:
        print(f"[FAIL] Async streaming test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("Starting XAgent Integration Tests\n")
    
    tests = [
        test_xagent_adapter,
        test_initialize_xagent,
        test_create_xagent_react,
        test_xagent_executor,
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    # Run async test
    import asyncio
    try:
        if asyncio.run(test_async_streaming()):
            passed += 1
        total += 1
    except Exception as e:
        print(f"[FAIL] Async test setup failed: {e}")
        total += 1
    
    print(f"\nTest Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("All tests passed! XAgent integration is working correctly.")
        return True
    else:
        print("Some tests failed. Check the output above for details.")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
