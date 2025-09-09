from uagents import Agent, Context
from pydantic import BaseModel

class FormData(BaseModel):
    name: str
    email: str
    message: str

agent = Agent(name="form_handler")

@agent.on_event("form_submission")
async def handle_form_submission(ctx: Context, form: FormData):
    ctx.logger.info(f"Received form submission: {form}")
    return {"status": "success", "data": form.dict()}
