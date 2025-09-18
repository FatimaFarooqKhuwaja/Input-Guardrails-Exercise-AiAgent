# Exercise 3 Objective: Make a gate keeper agent and gate keeper guardrail. The gate keeper stopping students of other school.

from agents import Agent, Runner, input_guardrail, GuardrailFunctionOutput
from pydantic import BaseModel
from connection import config


class GateKeeperOutput(BaseModel):
    response:str
    isStudentOfotherSchool:bool

gate_keeper=Agent(
    name="gate keeper agent",
    instructions
    ="Your school name is GIAIC. Stop the student of other school just allow students of GIAIC inside.",
    output_type=GateKeeperOutput
)

@input_guardrail
async def gate_keeper_guardrail(ctx,agent,input) -> GuardrailFunctionOutput:
    result = await Runner.run(gate_keeper,input,run_config=config)
    return GuardrailFunctionOutput(
        output_info= result.final_output,
        tripwire_triggered= not result.final_output
        
    )
    
student_agent=Agent(
    name="Student Agent",
    instructions="You are a student agent. You will answer students query.",
    input_guardrails=[gate_keeper_guardrail]
)    

result=Runner.run_sync(
    student_agent,
    "I am the student of GIAIC Can I go inside?",
    run_config=config
)    

print(result.final_output)






