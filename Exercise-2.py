# Exercise 2 Objective: Make a father agent and father guardrail. The father stopping his child to run below 26C.

from agents import Agent, Runner, input_guardrail, GuardrailFunctionOutput
from pydantic import BaseModel
from connection import config


class grardrail_output(BaseModel):
    response:str
    isTemperaturBelow:bool

guardrail_agent=Agent(
    name="Father Guardrail Agent",
    instructions="You are father guardrail agent Your task is to check if the user query is related to AC temperature and then cheak it is below 26C .",
    output_type=grardrail_output
)

@input_guardrail
async def father_guardrail(ctx,agent,input) -> GuardrailFunctionOutput:
    result= await Runner.run(guardrail_agent,input,run_config=config)
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered= not result.final_output
    )
    
son_agent=Agent(
    name="Son Agent",
    instructions="You are a son agent",
    input_guardrails=[father_guardrail]
    
)    

result=Runner.run_sync(
    son_agent,
    "The temperature is above 27C can I go outside?",
    run_config=config
)
print(result.final_output)

