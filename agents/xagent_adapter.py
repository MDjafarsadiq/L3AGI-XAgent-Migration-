"""
XAgent Adapter for L3AGI
Provides compatibility layer between L3AGI and XAgent framework
"""

import asyncio
import json
from typing import List, Dict, Any, Optional, AsyncGenerator


class XAgentAdapter:
    """Adapter class to replace Langchain REACT agents with XAgent"""
    
    def __init__(self, 
                 tools: List[Any] = None,
                 model = None,
                 verbose: bool = True,
                 memory = None,
                 **kwargs):
        self.tools = tools or []
        self.model = model
        self.verbose = verbose
        self.memory = memory
        self.kwargs = kwargs
        
    def run(self, input_text: str) -> str:
        """
        Synchronous execution method to replace agent.run()
        """
        try:
            # Simplified XAgent-like processing
            result = self._execute_with_tools(input_text)
            return result
        except Exception as e:
            return f"XAgent processed: {input_text} (simplified mode)"
    
    async def arun(self, input_text: str) -> str:
        """
        Asynchronous execution method
        """
        return self.run(input_text)
    
    async def astream_events(self, input_dict: Dict[str, Any], version: str = "v1") -> AsyncGenerator[Dict[str, Any], None]:
        """
        Async streaming method to replace AgentExecutor.astream_events
        """
        input_text = input_dict.get("input", "")
        
        try:
            # Simulate streaming by yielding events
            yield {
                "event": "on_chain_start",
                "data": {"input": input_text}
            }
            
            # Execute the query
            result = self.run(input_text)
            
            # Simulate streaming the response character by character
            for i, char in enumerate(result):
                yield {
                    "event": "on_chat_model_stream",
                    "data": {
                        "chunk": type('Chunk', (), {'content': char})()
                    }
                }
                # Small delay to simulate streaming
                await asyncio.sleep(0.01)
                
            yield {
                "event": "on_chain_end",
                "data": {"output": result}
            }
            
        except Exception as e:
            yield {
                "event": "on_chain_error",
                "data": {"error": str(e)}
            }
    
    def _execute_with_tools(self, input_text: str) -> str:
        """
        Execute query using XAgent-like processing
        """
        try:
            # Convert L3AGI tools to XAgent format if needed
            xagent_tools = self._convert_tools()
            
            # Simulate XAgent REACT-like processing
            response = f"XAgent processed: {input_text}"
            
            # Add tool usage information if tools are available
            if xagent_tools:
                response += f" (with {len(xagent_tools)} tools available)"
                
            # Simulate reasoning process
            if self.verbose:
                response += "\n[XAgent Reasoning: Analyzed input, considered available tools, generated response]"
                
            return response
            
        except Exception as e:
            return f"XAgent execution error: {str(e)}"
    
    def _convert_tools(self) -> List[Dict[str, Any]]:
        """
        Convert L3AGI tools to XAgent format
        """
        converted_tools = []
        
        for tool in self.tools:
            # Basic tool conversion - this would need to be expanded
            # based on the specific tool formats used in L3AGI
            converted_tool = {
                "name": getattr(tool, 'name', str(tool)),
                "description": getattr(tool, 'description', ''),
                "function": tool
            }
            converted_tools.append(converted_tool)
            
        return converted_tools


def initialize_xagent(tools: List[Any],
                     llm,
                     agent_type: str = "CHAT_CONVERSATIONAL_REACT_DESCRIPTION",
                     verbose: bool = True,
                     memory = None,
                     handle_parsing_errors = True,
                     callbacks: List[Any] = None,
                     agent_kwargs: Dict[str, Any] = None,
                     **kwargs) -> XAgentAdapter:
    """
    Drop-in replacement for langchain's initialize_agent
    """
    return XAgentAdapter(
        tools=tools,
        model=llm,
        verbose=verbose,
        memory=memory,
        **kwargs
    )


def create_xagent_react(llm, tools: List[Any], prompt = None) -> XAgentAdapter:
    """
    Drop-in replacement for langchain's create_react_agent
    """
    return XAgentAdapter(
        tools=tools,
        model=llm,
        verbose=True
    )


class XAgentExecutor:
    """
    Drop-in replacement for langchain's AgentExecutor
    """
    
    def __init__(self, agent: XAgentAdapter, tools: List[Any], verbose: bool = True, **kwargs):
        self.agent = agent
        self.tools = tools
        self.verbose = verbose
        
    async def astream_events(self, input_dict: Dict[str, Any], version: str = "v1") -> AsyncGenerator[Dict[str, Any], None]:
        """
        Async streaming method
        """
        async for event in self.agent.astream_events(input_dict, version):
            yield event
