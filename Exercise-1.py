# Exercise 1 Objective: Make a agent and make an input guardrail trigger. Prompt: I want to change my class timings 😭😭 Outcome: After running the above prompt an InputGuardRailTripwireTriggered in except should be called. See the outcome in LOGS

from agents import Agent, Runner, input_guardrail, GuardrailFunctionOutput
from pydantic import BaseModel
from connection import config

class guardrail_output(BaseModel):
    response : str
    queryOfChangeClassTimig:bool
    
Teacher_Agent= Agent(
    name="Teacher Guardrail Agent",
    instructions="Your task is to check if the user query is related to time /slot / class change. You will say contect with admin team",
    output_type=guardrail_output
)  
  
@input_guardrail
async def guardrail_function(ctx, agent, input) -> GuardrailFunctionOutput:
    result= await Runner.run(Teacher_Agent, input, run_config=config)
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=not  result.final_output
    )
    
Student_Agent = Agent(
    name="Student Agent",
    instructions="You are a student agent",
    input_guardrails=[guardrail_function]
)    

result = Runner.run_sync(
    Student_Agent,
    "I want to change my slot from Sunday morning to sunday afternoon.",
    run_config=config
)
print(result.final_output)