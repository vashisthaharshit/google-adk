from google.adk.agents.llm_agent import Agent
from google.adk.code_executors import BuiltInCodeExecutor

root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='A helpful assistant that can write and execute python code.',
    instruction='Answer user questions accurately, if in case you think that writing and executing code helps for giving better answer please write python code for it and execute that',
    code_executor=BuiltInCodeExecutor()
)
