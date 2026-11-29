from google.adk.agents.llm_agent import Agent
from google.adk.code_executors import BuiltInCodeExecutor

root_agent = Agent(
    model='gemini-3.5-flash-lite',
    name='root_agent',
    description='A helpful assistant that can write and execute python code.',
    instruction='Write and execute Python for calculations. Report the result',
    code_executor=BuiltInCodeExecutor()
)
